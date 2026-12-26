# 一份正场横向屏蔽与状态方程在零处的有限阶正则性

**条件定理，研究推导待复核。** 在[热磁远尾下界](tail.md)的共同热列上，固定 $t>0$，$\mu=\mathfrak m(t)$。用该页任一允许的幂 $a$，取整数 $k\ge1$ 使 $3+2k>a$。每一方向用真实逆温 $b_R=\beta_\chi-t/T_R$，磁场按 $h_R(H)=H/(R^3v_R)$ 加在第一分量 $X$ 上。$\Psi_t(H)$ 是[热磁状态方程](../thermal/equation.md)的实增压，$\Psi_t(0)=0$。

有如下等价判据。$\mu>0$ 当且仅当下面两项同时成立。

* 在某个固定 $H_0>0$，实际齐次纵场中的[横向质量](screen.md)满足
  $$
       \liminf_R R\,m_T(b_R,h_R(H_0))>0.                            \tag{1}
  $$
* 存在实常数 $c_j$，使
  $$
                 \Psi_t(H)=\sum_{j=1}^{k+1}c_j H^{2j}
                                     +o(H^{2k+2})\quad(H\to0).      \tag{2}
  $$

第二项只要求极限压力的有限阶展开。无需原格磁化率的一致上界，也不假设零场导数先于格距收敛。(1) 是正磁场的一项独立输入，不能由每个固定格距上正场有隙直接得到。以下还给出只用正实 $H$ 处压力导数的检验。没有在热 XY 证明两项共同成立。

## 任意横向轮廓的导数上界

先取任一有限铁磁 XY 图，实数列 $|f_x|\le1$，$Y_x=\sin\theta_x$。记
$$
       P(H,u)=c\log\mathbb E
             \exp\!\left\{\zeta\sum_x(H X_x+u f_x Y_x)\right\},
             \qquad c,\zeta>0 .
$$
右边以无场律计算。对每个 $H>0$ 及整数 $k\ge0$ 有
$$
 \boxed{\quad
     \left|\partial_H^{2k}\partial_u^2 P(H,0)\right|
       \le 2(2k+1)!\, D_k(H),\qquad
     D_k(H)=\left.\frac{(-1)^k}{k!}
                  \left(\frac{d}{dx}\right)^{k+1}P(\sqrt x,0)
                                                     \right|_{x=H^2}.
       \quad}                                                       \tag{3}
$$
$D_k$ 非负且随 $H>0$ 不增，由同向李杨乘积即可。此处横向 $f$ 可变号，导数界**不按支撑体积另付费用**。对两份 $|f|,|g|\le1$ 的极化取 $(f+g)/2,(f-g)/2$，至多另付因子二。

证明使用[稳定多项式的确定表示](../../../ising-to-o-n/work/lee/easy.md)中沿齐次纵场的步骤。取有限的[双荷稳定逼近](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，正负单体分别代入 $\mathrm i\zeta(v\pm w f_x)/2$。这是 $H=\mathrm i v,\ u=\pm w$ 的配分多项式，横场整体符号无关。按单体总数为偶得实系数。固定实 $w$ 时，$\operatorname{Im}v\ne0$ 使所有单体实部同为严格正或同为严格负，故关于 $v$ 只有实根。最高次项为各单体线性式的乘积，关于 $v$ 的次数为总次数。齐次化后沿 $v$ 双曲，依照所引页的 Helton–Vinnikov 定理，归一常数项为一后可写为
$$
                 \frac{\det(D+v I+w B)}{\det D},
              \qquad D=D^{\mathsf T},\quad B=B^{\mathsf T} .
$$
$D$ 可逆。对最高次项比较 $\det(vI+w B)$，$B$ 的本征值均为一些 $\pm f_x$，故 $\|B\|\le1$。这里不要求 $B$ 半正定。

记 $A=(D-\mathrm i H I)^{-1}$。对数的两次 $w$ 导数为 $-c\operatorname{Tr}(A B A B)$。再取 $2k$ 次 $H$ 导数，按 $r+s=2k$ 展开，每项除去模为一的因子为
$$
             c(2k)!\operatorname{Tr}(A^{r+1} B A^{s+1} B).
$$
按 Schatten Hölder，迹的模至多 $\operatorname{Tr}|A|^{2k+2}$。$D$ 的本征值按 $\pm\alpha$ 成对，故
$$
            c\operatorname{Tr}|A|^{2k+2}
                   =2c\sum_{\alpha>0}(\alpha^2+H^2)^{-k-1}
                   =2D_k(H)
$$
在逼近多项式上成立，正根按重数计。共有 $2k+1$ 项。送逼近极限，固定图的配分及偏导局部一致收敛，证明 (3)。

## 正实场导数与极限次序

取 $c=R^3/|\Lambda|,\ \zeta=1/(R^3v_R)$，$\Lambda$ 为自由大盒。先送体积、再送格距，记 $D_{k,R}$、$D_{k,t}$ 分别是相应的实际压力和极限 $\Psi_t$ 按 (3) 定义的函数。在 $H>0$ 的任一紧段，(3) 右边逐次收敛。确实 $\log(1+x/\alpha^2)$ 的非负线性组合在 $\operatorname{Re}x>0$ 的任一紧集上由 $x=1$ 的实值乘固定常数控制，先沿从零至 $x$ 的直线积分即可。实值的极限由[热压强](../thermal/bulk.md#结论和减除)给出，故正常族给出所需的导数收敛。

(2) 蕴含 $D_{k,t}(0+)<\infty$。这里需要避开可能逃到无限远的原格矩。可把上述李杨和写为对
$$
                \frac{\log(1+x s)}{\log(1+s)},\qquad 0\le s\le\infty
$$
的正测度积分，$s=0,\infty$ 取 $x,1$。总质量为在一处的增压。两次极限可在此紧区间抽取，$\Psi_t(0+)=0$ 排除 $\infty$ 处原子。于是对 $x>0$，
$$
                   \Psi_t(\sqrt x)=A x+\int_{s>0}\log(1+xs)\,d\rho(s)
$$
有 $A\ge0,\ \rho\ge0$。从一阶开始，扣除此前 Taylor 项后用
$$
       \frac{(-1)^{j-1}}{x^j}
          \left(\log(1+xs)-\sum_{l=1}^{j-1}
                             \frac{(-1)^{l-1}(xs)^l}{l}\right)
                   =\int_0^s\frac{v^{j-1}}{1+xv}\,dv
$$
及单调收敛，可知 (2) 等价于 $D_{k,t}(0+)<\infty$。这里低阶在 $s$ 接近零处由一处压强已有的 $\int_{s\le1}s\,d\rho<\infty$ 保证。特别有 $\Psi_t'(H)=O(H)$。

## 两个相隔的周期窗

假设 (1)。由[连续吸收时钟 (2)](../../../ising-to-o-n/work/large-charge/clock.md#事件与质量)，有 $c_*>0$ 使得
$$
            R\,m_T(b_R,h_R(H))\ge c_* H
                  \qquad(0<H\le H_0)
$$
在充分大的格距分母上一致。取整数 $L\ge1$，令 $f,g$ 是时间轴上周期 $4LR$ 的两份指示表，分别在每周期的第一、第三个 $LR$ 层带上取一，横向恒一。定义
$$
       V_R(H)=\frac1{X_R}\operatorname{av}_{x}
                \sum_y f_x g_y K_{b_R,h_R(H)}(x,y).
$$
平均只用一个时间周期。它等于前述有限盒的 $\partial_u^2 P$ 极化后取热力学极限。固定 $R$ 时，有限盒的正场横向核由零场全格可和二点上盖，远离盒壁的固定读数有真实极限，故极化式逐点收敛。下文对这些函数在有限个实点使用插值余项，可以先在有限盒上作。

正场横向整层和有[正转移谱](../../../ising-to-o-n/work/lee/screen.md#屏蔽判据)，其总和为 $M_{b_R}(h_R(H))/h_R(H)$。因两带至少相隔 $LR$，由几何尾，
$$
              0\le V_R(H)
                  \le C e^{-c_* HL}\frac{\Psi_R'(H)}H ,
                        \qquad 0<H\le H_0,                          \tag{4}
$$
$\Psi_R$ 是实际归一磁增压。反向在每个第一带的中间一半起点，保留第三带及横向距起点至多 $LR$ 的终点。用[正场检测 (4)](../../../ising-to-o-n/work/lee/phase/stop.md#上界与检测)，$2K_h(x,y)\ge G_b(x-y)-M_b(h)^2$。故对固定 $L$，先取格距再令正场趋零，
$$
  \liminf_{\epsilon\downarrow0}\liminf_R V_R(\epsilon)
                      \ge c L^3 G_t(4L) .                            \tag{5}
$$
确实所留点对的物理欧氏距不超过 $4L$，且有固定比例的体积。零场用分离热磁二点极限及其径向单调。误差至多 $C L^3[\Psi_R'(\epsilon)]^2$，由 (2) 消失。即使只假设 $\Psi_t'(0+)=0$，(5) 仍成立。

## 从小正场向零外推

固定 $0<\delta<1$，令 $u=L^{-1+\delta}$，取 $L$ 足够大使 $2ku\le H_0$。以 $u,2u,\ldots,2ku$ 作 $2k-1$ 次插值，在 $0<\epsilon<u/2$ 求值。插值权绝对值只依赖 $k$，按 (3) 余项至多 $C_k u^{2k}D_{k,R}(\epsilon)$。严格地先用有限盒的 $D_k(\epsilon)$ 再送体积极限。由 (4)，送格距后
$$
           \limsup_R V_R(\epsilon)
                \le C_k e^{-c_* L^\delta}
                      \sup_{0<H\le H_0}\frac{\Psi_t'(H)}H
                          +C_k u^{2k} D_{k,t}(\epsilon).
$$
取 $\epsilon\downarrow0$，由 (2)、(5)，
$$
                  G_t(4L)\le C_k L^{-3-2k(1-\delta)} .
$$
取 $\delta$ 充分小，若 $\mu=0$，即与[热磁场的幂下界 (1)](tail.md)矛盾。故 $\mu>0$。反过来正质量时 $K_h\le G_b/2$ 给 (1)，且[统一磁场无零带](zero.md#实际正质量列)给 (2)。证毕。

屏蔽条件 (1) 只用于 (4)。在上述选定的 $\delta$ 下，还可将其放宽为仅有一列 $L\to\infty$，使每个 $1\le j\le 2k$ 都有
$\limsup_R V_R(jL^{-1+\delta})=o(L^{3-a})$。这些读数只在非零实场上，且只在所选的有限几份剖面上。若另有 $\mu>0$，此放宽条件由 (4) 自动成立。
