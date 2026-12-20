# 每点只读一个有噪声的符号

取三维最近邻零场 XY 铁磁，$\beta>0$，假设全对齐磁化为零。不要求自旋律平移不变。固定任意一组正交轴 $X,Y$。在坐标和为偶数的点读 $\operatorname{sgn}X_i$，奇数的点读 $\operatorname{sgn}Y_i$。每点还独立地以概率 $\epsilon_i$ 将读数换成一枚独立公平符号，允许任意 $0\le\epsilon_i\le10^{-10}$。所得整格二值记录记为 $R$。

**定理。** 给定任意确定记录，剩余角的 Gibbs 规格有唯一态，且有限窗内的条件律对记录的远处变动有一致指数连续性。因此对任意两份原 Gibbs 态 $\eta,\xi$，
$$
               \boxed{\qquad
                \|\eta-\xi\|_{\rm TV}=\|\eta_R-\xi_R\|_{\rm TV}.
                           \qquad}                                  \tag{1}
$$
不同的极端 Gibbs 态可用任意远处有限多个这样的二值读数把误判率压到任意小。这里的判别也适用于[局部交比](fold.md)趋于零的任意速度。

这个结果比[四分区记录](quarter.md)在每点所需的信息更少。代价是对相邻点报告的方向有要求，且下文有一处有限区间算术计算，代码在 [bit.py](bit.py)。它不要求恢复某次抽样的具体自旋，也没有判定所有 Gibbs 态都给出相同的报告律。

## 温度范围和后验模型

证明可在 $0<\beta\le b=13/25$ 工作。由[红外估计及返回概率公式](quarter.md#一个足够的温度常数)，只要全对齐磁化为零，便有
$$
               \beta\le\frac13\sum_{n\ge0} b_n,\qquad
                 b_n\le0.91 n^{-3/2}\quad(n\ge1).
$$
这里 $b_n$ 是三维简单随机游走 $2n$ 步回原点的概率。[整数计算](bit.py)中取前 $1201$ 项，其和小于 $1.504$。余项至多 $1.82/\sqrt{1200}$。这就给出所需的 $\beta<b$。

固定每点报告。在该点以前一条有向坐标轴指向报告的半圆中心，后一轴垂直于它。自旋在这些坐标中写为 $s(\alpha)=(\cos\alpha,\sin\alpha)$。后验先验是右半圆的均匀律与左半圆的均匀律分别乘 $1-\epsilon_i/2,\epsilon_i/2$ 再相加。边权是 $e^{\beta s_i^{\mathsf T}J s_j}$，其中 $J$ 是反对角、非零项为 $\pm1$ 的正交矩阵，允许每条边不同。对下面的证明，耦合强度也可逐边落在 $[0,b]$。

基本估计为，在给定其余自旋后的任一对相邻点分布下，
$$
       \boxed{\qquad
         |\operatorname{Cov}(F(s_i),G(s_j))|
                \le 0.166 \sqrt{\operatorname{Var} F\,\operatorname{Var} G}
                  \qquad}                                           \tag{2}
$$
对任意实平方可积函数都成立。关键是 $6\cdot0.166<1$。

## 把两点最大相关压为一个单点算子

设两点的边强为 $\gamma\le b$，来自其它邻点的场为 $h,k$，长度至多 $5b$。记 $\mu_H,\nu_K$ 分别为两点的先验受场 $H,K$ 倾斜后的概率，$x,y$ 为两点自旋。可以选择均值 $m=\mu_H x,m'=\nu_K y$，使
$$
                H=h+\gamma J m',\qquad K=k+\gamma J^{\mathsf T}m.
$$
事实上右侧给出的场再取两份均值，是两个闭单位圆盘的积到自身的连续映射，用 Brouwer 不动点定理即可。于是 $|H|,|K|\le6b=3.12$。相对于 $\mu_H\otimes\nu_K$，目标分布的密度正比于
$$
                 L(x,y)=e^{\gamma (x-m)^{\mathsf T}J(y-m')} .
$$
令 $u(x)=\nu_K[L(x,\cdot)]$，$v(y)=\mu_H[L(\cdot,y)]$。由中心化和 Jensen，$u,v\ge1$。两点最大相关等于核
$$
                 L(x,y)/\sqrt{u(x)v(y)}
$$
在 $L^2(\nu_K)\to L^2(\mu_H)$ 上的第二奇异值。这是将两点条件期望算子用边缘密度平方根等距搬回所得，常数主方向的奇异值为一。减去秩一核 $1/\sqrt{uv}$，余项范数至多为未归一核 $L-1$ 的算子范数，因此只须控制后者。

置
$$
      t=67/25,\qquad D=\operatorname{diag}(\sqrt t,1/\sqrt t),\qquad
      \Phi(w)=\bigoplus_{n\ge1}\frac{w^{\otimes n}}{\sqrt{n!}} .
$$
$\Phi$ 取值于实张量 Hilbert 空间的正交直和。$D J D=J$，因而
$$
  L(x,y)-1
    = \left\langle\Phi\big(\sqrt\gamma D(x-m)\big),
         \left(\bigoplus_{n\ge1}J^{\otimes n}\right)
                    \Phi\big(\sqrt\gamma D(y-m')\big)\right\rangle .
$$
右侧把算子分成两个单点算子和中间一个等距变换。将 $\gamma$ 换成 $b$ 的特征向量，再对各次数乘 $(\gamma/b)^{n/2}$，这些乘子范数至多一。因此 (2) 由下面单点结论推出。在任一允许的先验、$|H|\le3.12$ 下，令
$$
       w=\sqrt b D(x-\mu_H x),\qquad
       \mathcal K(H)=\mathbb E_{\mu_H}\Phi(w)\otimes\Phi(w).
$$
则 $\|\mathcal K(H)\|\le0.166$。以下三节证明它。

## 精确半圆上的有限证书

先用精确报告后的半圆先验，允许较大的场盒 $|H_1|,|H_2|\le3.12$。因 $x_1\in[0,1]$ 而 $x_2\in[-1,1]$，故 $|w|^2\le b(t+4/t)<2.2$。取场盒内步长 $1/50$ 的格点。由第二坐标的反射，只须计算 $H_2\ge0$ 的一半，共 $313\cdot157=49141$ 点。证书检验的是
$$
                 \|\mathcal K(H)\|\le l=0.163
                             \quad\text{在这些格点上}.                \tag{3}
$$

说明把无限维算子变为二阶矩阵检验的过程。把特征映射的 Gram 算子写在 $L^2(\mu_H)$ 上，核为 $\exp(w\cdot w')-1$，取算子范数与 $\mathcal K$ 相同。将它分成 $X X^*+T$，其中 $Xz=w\cdot z$，$T\ge0$ 是次数至少二的部分。写
$$
 \begin{aligned}
      S&=\mathbb E ww^{\mathsf T},\qquad
      d_n=\mathbb E |w|^{2n}/n!,\qquad r=\tfrac{35}{24}d_6,\\
      t_*&=\sum_{n=2}^5 d_n + r,\qquad
      W=\sum_{\substack{i,j\ge0\\2\le i+j\le5}}
              \frac{v_{ij}v_{ij}^{\mathsf T}}{i!j!},
            \qquad v_{ij}=\mathbb E[w\,w_1^i w_2^j].
 \end{aligned}
$$
从第六次起的迹至多为 $r$，因为相邻迹项之比至多为 $2.2/7$。于是 $\|T\|\le t_*$，$X^*T X\preceq W+rS$。若 $\delta=l-t_*>0$，谱定理给
$$
          X^*(lI-T)^{-1}X
               \preceq l^{-1}\big(S+\delta^{-1}(W+r S)\big).
$$
因此只需
$$
            \delta>0,\qquad
            \delta lI-(\delta+r)S-W\succ0 .                          \tag{4}
$$
确实这给出 $\|(lI-T)^{-1/2}X\|\le1$，等价于 $XX^*\preceq lI-T$。

[计算代码](bit.py)使用 Arb 的实区间算术，逐点检验 (4) 的两个对角元、行列式和 $\delta$ 均为正。可在该目录运行下面的命令。

```sh
uv run --with python-flint python bit.py
```

给出全部积分的误差来源。先计算右半圆均匀先验的幂矩 $I_{ij}=\mathbb E x_1^i x_2^j$。$j$ 奇时为零，$I_{00}=1,I_{10}=2/\pi$，分部积分有
$$
         I_{i0}=\frac{i-1}{i}I_{i-2,0},\qquad
         I_{ij}=\frac{j-1}{i+j} I_{i,j-2}
$$
分别用于 $i\ge2$ 及偶数 $j\ge2$。两个方向的指数各截到次数 $44$，每个未归一矩的绝对余项至多
$2e^{6.24}3.12^{45}/45!<10^{-25}$。代码对每个矩先加上此半径的区间再做归一、中心化和 (4) 的检验。这个检验已运行通过。

## 格点之间的上界

在同一精确半圆场盒上置 $M=\sup_H\|\mathcal K(H)\|$。由
$\|\Phi(w)\|^2=e^{|w|^2}-1$ 有 $M<9$。对任一单位向量 $v$，令 $q=\langle v,\Phi(w)\rangle$，$F(H)=\mathbb E q^2$。沿任一场坐标 $H_i$ 求导，写 $b_i=x_i-\mathbb E x_i$，以下上点只微分这一坐标。由中心化，
$$
        \dot w=-\mathbb E[w b_i],\qquad
        \ddot w=-\mathbb E[w b_i^2].
$$
$\|\mathbb E ww^{\mathsf T}\|\le M$，所以 $|\dot w|\le\sqrt M$，$|\ddot w|\le2\sqrt M$。后一项使用 $|b_i|\le2$ 及 $\mathbb E b_i^2\le1$。对任一单位方向 $u$，从
$\langle\Phi(w),\Phi(z)\rangle=e^{w\cdot z}-1$ 求导得
$$
   \|\partial_u\Phi(w)\|^2\le(1+|w|^2)e^{|w|^2}<36,\qquad
   \|\partial_u^2\Phi(w)\|^2\le
                (2+4|w|^2+|w|^4)e^{|w|^2}<144 .
$$
所以 $|\ddot q|\le12M+12\sqrt M$。直接两次微分并配平方，
$$
 \begin{aligned}
   \ddot F
    &=\mathbb E[2(\dot q+q b_i)^2+2q\ddot q
                             -q^2(b_i^2+\mathbb E b_i^2)]\\
    &\ge -5M-2\sqrt M(12M+12\sqrt M)\ge-101M .
 \end{aligned}
$$
在长度 $1/50$ 的一维格距内用两端线性插值，$F$ 超出插值的部分至多 $101M/(8\cdot50^2)$。逐坐标各用一次，再对单位向量和场取上确界，由 (3) 得
$$
                     M\le0.163+0.0101 M,\qquad M<0.165 .
$$

## 误报的代价

回到 $|H|\le3.12$。场倾斜后的左半圆权重 $p$ 至多
$\epsilon_i e^{6.24}/(2-\epsilon_i)\le3\cdot10^{-8}$。比较精确半圆和误报模型，$w$ 中的中心移动至多 $2\sqrt{bt}\,p<3p$。在任意单位圆点及两个中心之间的整个线段上，$|w|^2\le4b(t+1/t)<6.4$。所以 $\|\Phi\|\le25$，一阶方向导数范数至多 $75$。沿用上节的单位向量测试，权重变动贡献至多 $625p$，中心移动贡献至多 $2\cdot25\cdot75\cdot3p$，合计小于 $0.001$。这就得到所需的 $0.166$，证明 (2)。

## 从单边估计到任意边界

取任意有限区域，报告固定。在相应 Gibbs 条件律的实 $L^2$ 中，令 $P_i$ 为给定除第 $i$ 点外所有点的条件期望，$Q_i=I-P_i$。令 $B_{ij}=0.166\,\mathbf1_{\{i\sim j\}}$，仅在区域内计边。若 $i\ne j$，则
$$
          \langle Q_i F,Q_j F\rangle
                   \ge-B_{ij}\|Q_i F\|_2\|Q_j F\|_2 .               \tag{5}
$$
先给定其它点。设 $T$ 从第二点的中心化读数到第一点，取条件期望，范数至多 $B_{ij}$，非邻点时为零。两点函数去掉常数后可正交分解成 $f(s_i)+g(s_j)$ 和同时与两单点空间正交的余项。这里单点空间的和闭，因为 $\|T\|<1$。余项在左侧只增加其平方范数。对单点之和，$Q_i F=f-T^* f$，$Q_j F=g-Tg$，两者内积为
$$
       -\big\langle(I-TT^*)^{1/2}f,\
                         T(I-T^*T)^{1/2}g\big\rangle .
$$
而不含 $T$ 乘子的两个因子范数正是相应的 $Q_i,Q_j$ 范数。得条件版本，积分再用 Cauchy–Schwarz 即得 (5)。

置 $F_s=\exp(-s\sum_iQ_i)F$，$d_i(s)=\|Q_i F_s\|_2$。微分平方范数并用 (5)，得
$$
                d_i'(s)\le-d_i(s)+\sum_j B_{ij}d_j(s)
                           \quad\text{几乎处处}.
$$
在可导的零点导数自动为零。故逐项 $d(s)\le e^{-s(I-B)}d(0)$。有限区域内 $F_s$ 趋于均值，因同时被所有 $Q_i$ 消去的函数只有常数。这里与乘积先验等价即可，不要求先验具有全圆支撑。对 $\langle F_s,G\rangle$ 积分得到
$$
       |\operatorname{Cov}(F,G)|\le
          \sum_{i,j}\|Q_i F\|_2\,(I-B)^{-1}_{ij}\,\|Q_j G\|_2 .      \tag{6}
$$

若 $F$ 支于有限集 $D$，$|F|\le1$，要改变 $D$ 的距离 $R$ 邻域外的自旋，可以在这个邻域内对两套边界场作线性插值。每个插值时刻其余五条邻边对单点给出的场仍至多为 $5b$，故 (6) 一致适用。导数是与边界场差之和的协方差，后者的 $\|Q_jG\|_2$ 仅在内边界非零且有统一上界。由
$$
              \sum_{j:\,|i-j|_1\ge R}(I-B)^{-1}_{ij}
                 \le\sum_{r\ge R}(6\cdot0.166)^r
$$
可得任意两套边界下 $D$ 的条件边缘总变差至多 $C |D|\,0.996^R$。积分掉邻域外自旋同样成立，给出整格唯一性和对远处报告的指数连续性。存在性由紧性和固定窗条件更新连续性得到。

给定全部报告后，内部的条件更新恰为这里分析的模型。因此每份 Gibbs 态都可从其报告律经同一个条件核恢复，两个方向分别压缩总变差即得 (1)。改动有限多个报告不改变这个条件核的尾事件概率，可先删去接触这些位置的所有边，用 (6) 的同一论证得到外部唯一性，再以正有界权恢复这些边。细节同[四分区的恢复](quarter.md#从报告恢复)。故区分两份不同极端态的尾事件也可用报告尾读出。
