# 四分量弱易轴有序的一个显式模

**研究推导，待复核。** 固定三维最近邻四分量模型的 $\beta\in\mathcal D_4$。在[四分量弱易轴有序](../disorder/four.md)的基础上，保留磁化很小而未必为零时的[偶读数与一臂](even.md)，得到常数 $C_\beta<\infty$，使得 $0<t\le1$ 时
$$
       \boxed{\qquad
       m_X(\beta,\beta,t)
              \ge\exp\!\left[-\exp\left(
                  C_\beta\,t^{-1}\log(e/t)\right)\right].
                \qquad}                                               \tag{1}
$$
同一个形式也适用于 $m_X(\beta+t,\beta,0)$ 及 $m_X(\beta,\beta-t,0)$，后者只取 $0<t\le\min(1,\beta/2)$，并可放大常数。这由[三种扰动的传递](pin.md#三种扰动的传递)和各自单调性得到。(1) 远弱于 [二、三分量的线性下界](../disorder/axis.md#从不可和到任意弱的易轴有序)。

以下只须取足够小的 $t$。若原模型已有序，单调性即给 (1)，故设 $m_*(\beta)=0$。沿用[四分量证明](../disorder/four.md)的记号，$m(s,q)$ 对应指数
$$
  \sum_{ij}\left[\beta(X_iX_j+Y_iY_j)
             +(\beta-q)(Z_iZ_j+W_iW_j)\right]+s\sum_i X_i^2 .
$$
以 $\lambda_{s,q}$ 记无场偶环面上 $a_i=X_i^2+Y_i^2$ 的联合律。取表后，只在第一块上另加场 $hX_i$，相应 $X_i$ 均值为 $g_i(a;s,h)$，单位角余弦均值为 $m_i(a;s,h)$。写 $M_\Lambda(s,q,h)=\lambda_{s,q}g_i(a;s,h)$。置
$$
             m_t=m_X(\beta,\beta,t),\qquad b=c_0 t.
$$
由[无序矩形的比较](../disorder/four.md#假设存在易轴无序区)，可固定只依赖 $\beta$ 的 $c_0>0$，使 $0\le s,q\le b$ 时 $m(s,q)\le m_t$，且 $b<\beta/2$。

## 上尾参数的依赖

先量化[条件磁化上尾 (1)](../disorder/sprinkle.md#结论)。对任一固定 $B\ge1$、$0<\delta\le1$ 和固定的参数范围，取充分大的常数 $C_B$，令
$$
             K_\delta=C_B\,\delta^{-1}\log(e/\delta).
$$
当 $\log R\ge \exp(K_\delta)$ 时，其结论成立，判定大磁化的指数 $\epsilon$ 可取 $\exp(-K_\delta)$。这里及下文的常数还可依赖固定的 $\beta$ 和参数范围。

确实，[辅助径向权 (5)](../disorder/sprinkle.md#辅助的径向权)可取 $v_*=c\delta$。在[条件于大磁化](../disorder/sprinkle.md#条件于大磁化)的反证中，Markov 不等式给同一对有序的表，使得
$$
      m_o^{\rm low}\le R^{-1/2},\qquad S_*\le C B\delta^{-1}\log R .
$$
设 $L=-\log m_o^{\rm low}\ge(\log R)/2$。对[水平带证明](../disorder/band.md#删去一个水平带的代价)取 $C_1=C(1+B/\delta)$。当 $m_o(1)\ge e^{-L/2}$ 时，所用增强线的 $1\le z\le2$ 上，$d=\log(m_o(z)/m_o^{\rm low})\ge L/2$，$S_*\le C_1 d$。取 $w=C\log(2+C_1)$。该证明的 (4) 中指数小的单和至多为 $C C_1 d e^{-d/3}$，双和可由 $A(y)B(y)$ 控制。因积分均值至多 $C C_1 e^{-w}$，充分大绝对倍数的 $w$ 及 $d\ge Cw$ 即保证在一组长度至少 $cd$ 的带中心上，撤带后的磁化至多为原值一半，且 $L_y\le Cw C_1$。于是该文末式给
$$
    c d\,e^{-CwC_1}\le \int D_y\,dy
             \le Cw\sqrt{C_1 d\,\partial_z\log m_o(z)}.
$$
因此 $\partial_z\log m_o(z)\ge L\exp[-C C_1\log(2+C_1)]$。从一到二积分，用 $m_o(2)\le1$，即得 $m_o(1)\le R^{-\exp(-K_\delta)}$，放大 $C_B$ 还可使不等式严格。$m_o(1)<e^{-L/2}$ 时直接成立。这核对了所需上尾参数，特别是 $B$ 在下文只需固定一次。

## 保留小磁化的场上界

在 $0\le s\le b/2,\ 0\le q\le b$，对 $0<h\le 1$ 有
$$
 \limsup_\Lambda M_\Lambda(s,q,h)
          \le C_\beta\big[m_t+h^{1/80000}+ b^{-1}h^{1/4}\big].
                                                                        \tag{2}
$$
沿用[冻结上界的证明](../disorder/four.md#冻结环境后另加场的上界)，沿 $s$ 取积分区间 $[s,s+b/2]$。在积分的几乎每处采用[正磁化下的一臂 (1)](even.md)，其余不变。具体地，$Q_n$ 中场边及普通开边增量的总成本在积分后至多 $C n^3 h$。零场一臂在积分后的上极限至多 $C b(m_t+n^{-1/20000})$。除以 $b/2$，取 $n=\lceil h^{-1/4}\rceil$，得到 (2)。另一方面，有常数 $c_\beta>0$ 使
$$
           \liminf_\Lambda M_\Lambda(0,0,h)\ge c_\beta\sqrt h ,
                                                                        \tag{3}
$$
见[同一读数的下界](../disorder/four.md#同一读数的下界)。

## 选择有限场尺度

置
$$
     \rho=1/400000,\qquad B=4/\rho,\qquad
     \delta=b/8,\qquad K=K_\delta,\qquad
     l=\exp(-e^{3K}),\qquad p=l^{1/3},\qquad \kappa=\rho e^{-K}.
$$
反设 $m_t\le l$。对 $b/8\le s\le b/4$，由 (2)、条件角单调性和 $M_\Lambda$ 单调性，
$$
   \lambda_{s+\delta,\delta}g_i(a;s,2l+p)
        \le M_\Lambda(b/2,\delta,2l+p)
        \le l^\rho
$$
只要 $K$ 的常数充分大，再将环面取得充分大。这用到 $1/(3\cdot80000)>\rho$，也可吸收 $b^{-1}$ 所乘的高次幂。取 $R=l^{-\rho}$ 即有 $\log R=\rho e^{3K}\ge e^K$。上尾比较给
$$
 \lambda_{s,0}\{m_i(a;s,2l+p)\ge l^\kappa\}\le l^4.
$$

最后原样用[标记揭示 (11)](../disorder/four.md#独立标记决定的事件)及[场的小区间积分](../disorder/four.md#在场的小区间上去掉少数大值)，对 $U_\Lambda(s)=\int_l^{2l} M_\Lambda(s,0,h)\,dh$ 得
$$
  U_\Lambda\le C_\beta(l^{5/3}+l^4)+C_\beta l^\kappa
                                (U_\Lambda+\partial_s U_\Lambda).
$$
由 (3) 和单调性，$c_\beta l^{3/2}\le U_\Lambda\le l$。吸收后在 $[b/8,b/4]$ 上积分，得
$$
       c_\beta b\,\exp(\rho e^{2K})\le C_\beta(1+e^{3K}).
$$
这对充分小的 $b$ 不可能。于是 $m_t>l$，代回 $b=c_0t$ 及 $K$ 的定义得到 (1)。常数没有作最优化，特别是在上尾估计中仍使用了撤去整个水平带的配分比。
