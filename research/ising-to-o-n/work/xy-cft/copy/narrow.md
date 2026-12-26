# 另一张光面上的横向窗不必增长

**条件定理，研究推导待复核。** 用[一次磁信号](signal.md)的条件、$X,Y,\xi,\epsilon$ 及 $L=\epsilon^{-1/2}$。在构造中预先取 $\operatorname{supp}G\subset[-1,1]$，则该页 (1) 可取
$$
                              w=4
$$
独立于 $\epsilon$。因此在[逐窗比较](row.md#左侧的同一张方窗)中，如果不共形，按单位横长的信息下界会是 $c n^{1-2d}/(\log n)^2$。这里仍用 $d=\Delta-1/2\in(0,1/4)$。这只加强信号所占的横宽，没有以此撤掉初始两侧的线性信息上界。

## 按重心拆去长窗的导数

用[另一光向的同一份光面测度](../action/moment.md#两个二次矩的谱序)，写
$$
     \widetilde Y=\widetilde P_y/H,\qquad
     H\widetilde R^2=\int (y-\widetilde Y)^2\,d\widetilde\mu(y),
       \qquad H=P_u .
$$
先看未伸缩的 $\zeta_L$，其一次变量为 $q=H,k,m$，
$$
  \zeta_L(q,k,m)=F_0(q,k,m)\widehat G_L(k),\qquad
  F_0(q,k,m)=\widehat h(q+p)\widehat F(q-p),\qquad
  p=(m^2+k^2)/(4q).
$$
按[一次半径谱序](../atlas/causal.md#三种半径)及[一次微分形式](../coboundary/parabola.md#结论)，去掉重心后只余 $m$ 的导数，因此
$$
     \langle \zeta_L,H\widetilde R^2\zeta_L\rangle
          \le C\int dq\,dk\,m^{2d-1}dm\,
                         |\partial_m F_0|^2|\widehat G_L(k)|^2
          \le C' .                                                  \tag{1}
$$
这里联合非负量的期望按形式解释。最后一步用[信号的二次矩证明](signal.md#取高而有宽度的动量)中 $m=\sqrt q\,z$ 的估计。同一估计也给
$$
          \sup_k \int dq\,m^{2d-1}dm\,|\partial_k F_0(q,k,m)|^2
                    \le C .
$$

$\widetilde Y$ 在这些坐标中为 $-i\partial_k$。把 $F_0(q,k,m)$ 换成 $F_0(q,0,m)$ 后，所得波包按 $\widetilde Y$ 支在 $[-L,L]$。此步只需在 $H$ 的平方根半范数比较。由前式及沿 $k$ 的积分，有
$$
 \begin{aligned}
    \langle\zeta_L,H\mathbf1_{|\widetilde Y|>L}\zeta_L\rangle
    &\le C\int k^2|\widehat G_L(k)|^2\,dk
         \le C'L^{-2}.
 \end{aligned}                                                       \tag{2}
$$
准确地，可在 $L^2(dq\,dk\,m^{2d-1}dm)$ 中直接对 $\sqrt H$ 乘过的向量使用重心投影。这样无需去掉 $k$ 依赖后的波包在 $dq/q$ 上的额外可积性。

## 窗外总量

若 $|\widetilde Y|\le L$，则 $|y|>4L$ 时 $(y-\widetilde Y)^2\ge9L^2$。由 (1)–(2) 有
$$
          \langle\zeta_L,\widetilde P_{\mathbf1_{|y|>4L}}\zeta_L\rangle
                            \le C L^{-2}.
$$
伸缩为 $\xi$ 后，横坐标乘 $1/L$，总量乘 $L^2$，故
$$
        \langle\xi,\widetilde P_{\mathbf1_{|y|>4}}\xi\rangle\le C .
$$
这表明[窗外位移](signal.md#窗外位移)中的范数误差至多 $C\sqrt{\epsilon(1+s)}$。在 $s=0$ 及以 $ds/s^2$ 于 $[1,\infty)$ 取平均时都是 $O(\sqrt\epsilon)$，小于 $\epsilon^d$ 的主项。其它各步不变。
