# 周期盒上给常数模加权，保留磁化率作参数

研究推导，待复核。以下几页把[边长平方阶的水平穿越](level.md)推至分量数只须超过边长乘对数幂。还得到在这个尺度上随距离增长的逐边导数。做法是在无外场时给常数模附加微弱正耦合。先不微分，直接校准二点方程中的局部修正。最后用高阶导数界取回真正的逐键导数。

## 设定

三维最近邻，边长 $L$ 为充分大偶数，$n=L^3$，$\beta=Nb$。始终在指数中另加
$$
          \frac{N h}2 F_0,\qquad
     F_0=\frac1n\left|\sum_i s_i\right|^2,\qquad 0\le h\le A/L^2 .
$$
$h$ 是附加键参数。记 $C_{ij}=s_i\cdot s_j$，$g(i-j)=\mathbb E C_{ij}$，$\chi=\mathbb E F_0=\sum_x g(x)$，并假设
$$
            A^{-1} L^2\le\chi\le A L^2,\qquad N\ge L .                \tag{1}
$$
$A\ge1$ 固定，常数允许依赖于 $A$。记 $W$ 为单位正格点 Laplace，$P_0$ 为常数投影，$c=1-1/N$，定义
$$
  q=h+c/\chi,\qquad G=(bW+q I-h P_0)^{-1},\qquad
               G_\infty=U/b,\quad U=W_{\mathbb Z^3}^{-1}.
$$
把平移不变矩阵与其一行等同。$G_\infty$ 限制到周期盒时，用每坐标距零最近的代表。下文 $\langle x\rangle=1+|x|_\infty$，$\ell=\log(2L)$，$\lesssim_*$ 允许乘固定的 $\ell$ 幂。

## 选取质量的恒等式

置 $a_{ij}=b\mathbf1_{i\sim j}+h/n$，$J_i=\sum_l a_{il} C_{il}$，定义
$$
   K(x)=N\operatorname{Cov}(C_{0x},J_0),\qquad
                    \bar K=\frac{\sum_x K(x)}{\chi} .
$$
则
$$
 \boxed{\begin{aligned}
       q &=c-6b(1-g(e_1))+h\chi/n+\bar K/N,\\
       g &= cG+\frac1N G*(\bar K g-K).
 \end{aligned}}                                                       \tag{2}
$$
事实上，[球面分部积分](level.md#平均二点的方程)给出
$$
 (bW+q_0 I-hP_0)g=c\mathbf1_0-K/N,\qquad
             q_0=c-6b+\mathbb E J_0.
$$
这是各点的恒等式，对角上 $K(0)=0$。求和知 $q_0=q-\bar K/N$，得到 (2)。在本页 $*$ 为位置卷积。

有一致界
$$
 b\asymp1,\quad |K(x)|\le C\left(g(x)+\sum_{y\sim0}g(x-y)+h\chi/n\right),
           \qquad |\bar K|\le C.                                      \tag{3}
$$
先用[指定一条腿](cumulant.md#结论)的二点积版本，指定 $x$，得到第二个界，暂时把 $C$ 换成 $C(1+b)$，求和对 $\bar K$ 也一样。因此第一式 (2) 和 $q\lesssim L^{-2}$ 排除过小的 $b$。上界用偶周期红外界
$$
        0\le\widehat g(k)\le\frac1{b\lambda(k)}\quad(k\ne0),
      \qquad \lambda(k)=4\sum_{j=1}^3\sin^2(\pi k_j/L) .             \tag{4}
$$
确实 $1-\chi/n\ge1/2$，且 $\sum_{k\ne0}\lambda(k)^{-1}\lesssim n$。

说明附加项对[周期高斯支配](../../../ising-to-o-n/work/continuity/periodic.md#从等长到连续)的影响。对最近邻的平方差加确定性梯度，即把 $s_i-s_j$ 换成 $s_i-s_j-v_i+v_j$，保留附加项不动。沿任意两张对置的键中面，跨面的梯度项在展开平方后由 $s-v$ 与其对侧的内积指数给出，跨面的附加项由两半自旋和的内积指数给出，系数均非负。所以配分的平方至多等于两种复制半盒配分的乘积上界，这是两份幂级数展开后的 Cauchy 不等式。固定 $v$ 的均值为零时，最近邻平方差保证最大值存在。可在所有最大值中选最近邻标签不等的键数最少者。若存在一条不等键，取该键中面，复制任一半盒再平移标签回零均值仍为最大值。两份不等键数的平均严格下降，因为跨面键在两份中全相等。故可取常标签。二次展开、对各分量求和即得 (4)。

## 空间平均与初始误差

任意边长 $d\in[1,L]$ 的盒 $B_d$（允许平移）满足
$$
            \sum_{x\in B_d}g(x)\lesssim d^2 .                         \tag{5}
$$
用较大盒的自相关除以 $c' d^3$ 再平移来支配指标。因 $g\ge0$ 且其谱非负，平移后求和不大于不平移。对常数模用 (1)，其余用 (4)，按 $|k|\le L/d$ 与补集分开，后者用 Parseval。$d$ 与 $L$ 同阶时直接用 (1)。

称支撑在边长 $O(d)$ 的盒、逐点绝对值至多 $C d^{-3}$ 的实或复权为尺度 $d$ 的窗口。光滑窗口要求每取一次格差再除以 $d$，到任何所用的固定阶。由 (5)，此窗口在[点积累积量界](cumulant.md#结论)中的范数至多 $C d^{-1/2}$，与任意单点或另一窗口的二点至多 $C/d$。符号可拆开。固定数目的标签联合取光滑权时，均可按各自尺度分格再展开 Fourier 级数，见[矩形测试](weak.md#矩形测试的计算)。在一张分格中，除窗口间距限制外的代价就是权的大小乘各盒体积。

另有
$$
 \begin{gathered}
   |G(x)|\lesssim \langle x\rangle^{-1},\qquad
   \|G-G_\infty\|_\infty\lesssim L^{-1},\\
   \epsilon:=\|g-G_\infty\|_\infty
            \lesssim N^{-1/2}+L^{-1}.                              \tag{6}
 \end{gathered}
$$
对 $G$ 先不计 $hP_0$，只影响一项大小 $O(1/L)$ 的常函数。对质量参数 $s\asymp L^{-2}$ 的 $(bW+sI)^{-1}$ 用[全格的指数界和周期化](periodic.md#格林核的界)，非零平移相加为 $O(1/L)$，全格去质量由频率积分只花 $O(\sqrt s)$。此周期核的任意固定阶 $j$ 的差分也至多 $C_j\langle x\rangle^{-1-j}$，沿用同处的分部积分，阶数增加到 $j+5$ 即可。

对于 $g$，令 $s=N^{-1}+L^{-2}$，把 (2) 改写成
$$
 (b W+s I)g=c\mathbf1_0+(s-q+\bar K/N)g+h\chi/n-K/N .
$$
用上面全格界，此时周期格林核至多为 $C \exp(-c'\sqrt s\langle x\rangle)/\langle x\rangle$。由 (5) 分层，它与 $g$ 及 $|K|$ 的卷积均至多 $C/\sqrt s$。常数项对解的贡献至多 $C/L$。同样与 $G_\infty$ 比较即得 (6)。

## 在真实二点上取对角测试

以下只使用
$$
  r_0=\left\lfloor c_0\min(\sqrt N,L)\right\rfloor,\qquad
                   4\le r\le r_0 ,
$$
$c_0$ 取充分小。把[无质量测试 (6)](../../../ising-to-o-n/work/phase-diagram/diagonal.md#三修正截断造成的系数误差)的 $T^z_{ij}$ 按半径 $r$ 平移到周期盒。它满足
$$
 \sum_j T^z_{ij}G_\infty(i-j)=\mathbf1_{i=z}.
$$
在层
$$
 s\asymp\max(\langle i-z\rangle,\langle j-z\rangle),\quad
                 u\asymp\langle i-j\rangle,\qquad u\lesssim s\lesssim r
$$
上用光滑二进分割，权至多 $C s^{-4}/u$，质量至多 $C u^2/s$，可以对 $i,j$ 各按尺度 $u$ 展宽。将 $bW_i$ 分部到测试，作用在对称零对角表时只余 $s\asymp r$ 上各 $u$ 层至多 $C u/r^2$ 的质量，仍能按 $u$ 展宽。以上为[测试核及分部的分层](weak.md#在插入端作第二次测试)，由未截断的两变量方程和截断差分给出。所有这些界都指绝对质量。

作一次修正
$$
 \begin{aligned}
  B_{zi}&=\sum_j T^z_{ij}(g(i-j)-G_\infty(i-j)),\\
  \nu(z)&=[(I+B)^{-1}]_{0z},\qquad
         T'_{ij}=\sum_z\nu(z)T^z_{ij}.
 \end{aligned}
$$
这些矩阵对角测试的中心现为零。由原测试的行和
$$
  |B_{zi}|\le C\epsilon\,\mathbf1_{|i-z|\le r}\langle i-z\rangle^{-2},
   \qquad
  |\nu(z)-\mathbf1_{z=0}|\le C\epsilon\langle z\rangle^{-2}.         \tag{7}
$$
确实由 (6) 可取 $C\epsilon r$ 充分小，作 Neumann 展开。与上述正上界一次卷积将权 $\langle z\rangle^{-2}$ 至多增至 $C\epsilon r\langle z\rangle^{-2}$，在 $|z|>2r$ 用近距和，其余用三维的二次倒数卷积至多为 $C/\langle z\rangle$。所以 $\sum|\nu|\le2$。有精确等式
$$
                    \sum_j T'_{ij}g(i-j)=\mathbf1_{i=0}.            \tag{8}
$$
故上述两个分层的估计均可先固定 $z$ 使用。还要保留两项空间界
$$
 \begin{aligned}
    |T'_{0j}-T^0_{0j}|&\le C\epsilon\,
             \mathbf1_{|j|\le2r}\langle j\rangle^{-4},\\
    \sum_j|T'_{ij}|&\le C\langle i\rangle^{-2}.                      \tag{9}
 \end{aligned}
$$
第一式在 $s$ 层用 $C s^{-4}/\langle j\rangle$ 乘 $|z|\lesssim s$ 的质量 $C\epsilon s$，按 $s\gtrsim\langle j\rangle$ 相加。第二式与 (7) 同算。$T'_{0j}$ 关于 $j$ 偶对称，因原测试以偶截断作成，$g$ 也偶。注意若 $r$ 改变，$B,\nu,T'$ 都跟着改变。

## 插入边的方程

沿用[连续插边](star.md#统一记号)的 $F_I(i,j)=N^{|I|}\kappa(C_{ij},(C_e)_{e\in I})$，允许自环与重复，$F_\varnothing(i,j)=g(i-j)$。对非空表 $I$ 定义
$$
    H_I(i)=\sum_l a_{il}F_I(i,l),\qquad
    D_I(i)=H_I(i)+\sum_{e=(i,v)\in I} F_{I-e}(i,v).
$$
接触和对每个端点分别求和。只需 $|I|=1,2$。以 $V=(i,j)$，$J=I-e$，有
$$
 \begin{aligned}
 b W_i F_I(i,j)
  ={}&-D_I(i)g(i-j)
       +\sum_{e=(i,v)\in I}F_J(v,j)
       -\sum_{\varnothing\ne B'\subsetneq I}
                      D_{B'}(i)F_{I-B'}(i,j)+E_I(i,j),\\
 E_I(i,j)
  ={}&(-q+\bar K/N) F_I(i,j)+h(P_0 F_I)(i,j)
           -N^{-1}H_{I+V}(i)
           -N^{-1}\sum_{e=(i,v)\in I}F_{J+(i,v)}(i,j) .
 \end{aligned}                                                       \tag{10}
$$
这是在基准作用上再加 $N\sum t_e C_e$，按各 $t_e$ 求导后置零的[精确方程](star.md#统一记号)。$H$ 仅用基准作用中的 $a$。对 $q-\bar K/N$ 应先写成 $q_0$ 再微分，其中 $\mathbb E J_i$ 的非空导数组就是 $H$。因 $q\lesssim L^{-2}$，误差各项都带 $O(r_0^{-2})$。对 (10) 施以 $T'$ 后，第一项恰为 $-D_I(0)$。任意其它中心用平移。下页用此式处理[插入边与测试中心共点](recenter.md)。
