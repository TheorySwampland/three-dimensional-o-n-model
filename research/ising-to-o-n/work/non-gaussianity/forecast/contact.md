# 完整四阶型的近场与三壳检验

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)先取同温周期热力学极限，W 和 $3/2<\rho<2$ 的宽二荷纪录。取[两次横向报告](four.md#四阶型)的连续极限，沿用 $S,d,G$ 与大盒 $D$。本页仍按大窗磁亏损除四阶式，包含[无穷远的四次余量](projection.md#两个分别半正定的部分)。

## 结论

记
$$
            p(r)=\int_{|x|\le r}G(x)\,dx,\qquad
                    q(r)=r^3/p(r).
$$
小球 $B_r(x)$ 用作测试时代表其指示。球心在任意固定内紧集，单窗 $d(B_r)$ 与球心无关。取一列 $r\downarrow0$，要求
$$
 \begin{aligned}
   G_r(u)&=q(r)G(r u)\longrightarrow \mathcal G(u)
                    &&\text{离零点局部一致},\\
   G_r(u)&\lesssim |u|^{-\rho'} &&(0<|u|\le1,\quad \rho'<2),\\
   \limsup_{R\to\infty}
       \frac{R^2\mathcal G(R)}{\int_0^{2R} t\mathcal G(t)\,dt}&>0 .
 \end{aligned}                                                      \tag{1}
$$
末行可用分母的正上增长指数代替。再要求
$$
                   d(B_r)=o(r^3p(r)^3).                         \tag{2}
$$
由 (1) 及[两次报告 (1)](four.md#结论)，(2) 也适用于 $B_{Lr}$，$L>0$ 任意固定。确实在该较大球上 $G\mathbf1_{B_r}\gtrsim_L p(r)$，而 $G\mathbf1_{B_{Lr}}\lesssim_L p(r)$，故 $d(B_{Lr})\lesssim_L d(B_r)$。这里的指示由[一次逼近](compact.md#结论)传入。

例如小球与大窗的自身方差归一亏损之比在格距以后按上述半径列有界，便满足 (2)。事实上 $G(B_{Lr},B_{Lr})\asymp_L r^3p(r)$，且 $q(r)\to0$。假设 (2) 也允许这个亏损比无界，只须是 $o(1/q(r))$。

则对任意固定非负光滑内支大窗 $a$，在各内紧集上一致有
$$
     \boxed{\qquad
             S(a,a;B_{Lr}(x),B_{Lr}(x))=o(r^3 p(r))
                            \qquad(L\text{ 固定}).
           \qquad}                                                  \tag{3}
$$
三四分量可直接用[两个窗的亏损相乘](../frame/product.md#先换配对方向再作两次-cauchy)，这里的证明不使用振幅负关联。按[磁谱平均](projection.md#折回磁谱)，对于 $M_j,U_j$ 还有
$$
       \frac1{R^3}\sum_j|\widehat\psi(j/R)|^2\,
                       \frac{M_j+U_j}{p(1/R)}\to0,\qquad
       \frac1{R^3}\sum_{|j|\le R}\frac{M_j}{p_j}\to0,
                              \qquad R=1/r .                       \tag{4}
$$
$\psi$ 为非负光滑紧支窗。第一式是有号的。下面也说明其与 (3) 的关系。

## 局部单位及报告

简写 $p=p(r),q=q(r)$，对有界紧支测试 $f$ 记
$$
                  f_{x,r}(y)=p^{-1} f((y-x)/r).
$$
在 $x+r u$ 处 $G f_{x,r}$ 恰为 $G_r f(u)$。对固定支撑及固定模界的测试，按[光滑大窗 (7)](four.md#一条光滑大窗)和 (2)，
$$
 \begin{aligned}
     S(a,a; f_{x,r},h_{x,r}) &=O(q),\\
     S(f_{x,r},g_{x,r};h_{x,r},k_{x,r}) &=o(q),\\
     S(a,f_{x,r};g_{x,r},h_{x,r}) &=o(q).
 \end{aligned}                                                      \tag{5}
$$
首式由 $S(a,a;\cdot,\cdot)$ 的逐项正性及 $G$ 的球积分得出。第二式用四窗的共同非负包络，第三式先拆正负，再对第一对用 Cauchy，其平方上界为 $O(q)o(q)$。这些估计允许 $a$ 换成固定大窗的有界倍。

现在按[薄壳检验](shell.md#设定与结论)选定 $B,Q,n,m$，用核 $\mathcal G$，有报告正底。在原大盒内取
$$
                  Q_{x,r}(y)=p^{-1} Q((y-x)/r).
$$
相应报告矩阵用 $p^{-1/2}B$ 作同样缩放。换回 $u$ 坐标并在二阶空间作等距缩放，正底只把 $\mathcal G$ 换成 $G_r$。由 (1) 和核的局部一次收敛，二阶、连续函数两个空间上的核算子范数都收敛，因此原正底减半仍可用。这里各算子都限在一座足够大的固定盒内；报告以外没有动输入。连续函数空间的逆存在，可用紧算子的 Fredholm 择一定理，因相应的齐次方程在二阶空间已无非零解。

以 $P$ 表 $\mathcal G$ 的 $P_Q$，对 $G_r$ 用 $P_r$，对大盒用 $\widetilde P_{x,r}$。于是
$$
  \widetilde P_{x,r} n_{x,r}=(P_r n)_{x,r},\qquad
        P_r n\to Pn\quad\text{一致},
$$
$m$ 同理。再记 $e_-=(1,-1,0)^\top$，$X=a e_-$。有
$$
            \widetilde P_{x,r}X=X+(z_{x,r})_{x,r},
$$
此处内层函数 $z_{x,r}$ 支在报告位置，且模有固定上界。确实由逆式，内层修正为 $P_r Q J (G X)(x+r\,\cdot)$。为避免双重下标，以下直接将这个修正称为局部列。

## 只读一根零方向分量

记 $\mathcal K$ 为时间列用 $-\mathrm iY^0$、两根横列用 $Y^1,Y^2$ 时的负四阶累积量除以 $\eta^4$ 的极限。对任意两个逐点闭未来输入 $E,F$，有
$$
      \mathcal K(\widetilde P_{x,r}E,\widetilde P_{x,r}E,
                       \widetilde P_{x,r}E,\widetilde P_{x,r}F)\ge0 .
$$
这是[同一报告的三比一次序](pump.md#同一报告的次序)，只须对所用类空行援用[有号报告 (1)–(4)](../harmonic/report.md#结论)和[逐点的实锥](../blocktilt/boost.md#实锥)。具体地，先固定 $r$ 和 $x$，在每份真实有号记录上沿第一个方向读第二个方向的对数导数，三次项非正；再转移并取格距极限。报告行的模可以依赖此处已经固定的 $r$。后面才送 $r\to0$，没有假设报告精度对格距的任意幂增长。

实际的色配对给出
$$
   \mathcal K(X,X,X,V)=0,\qquad
   \mathcal K(X,X,V,W)=2 S(a,a;\ell V,\ell W),
                          \qquad\ell=(1,1,0).
$$
这是因为 $X$ 读两枚同一符号的纯荷，另两枚只可能读取反号分量。取 $E=X+t n_{x,r}, F=m_{x,r}$，固定 $t>0$。在三比一不等式内展开第一列，刚才两式中后一式的局部列是 $(z_{x,r}+tP_r n)_{x,r}$ 和 $(P_r m)_{x,r}$。只有一份或没有 $X$ 的项由 (5) 为 $o_t(q)$。含两份 $X$ 的项中，$z_{x,r}$ 的代价由首式 (5) 为 $O(q)$，常数不依赖 $t$。所以除以 $6t q$，先送 $r\downarrow0$ 再让 $t\to\infty$，可得
$$
        \liminf_r q^{-1}
          S(a,a;(\ell Pn)_{x,r},(\ell Pm)_{x,r})\ge0 .               \tag{6}
$$
在 $P_r$ 换回 $P$ 时用 (5) 首式。结论对球心一致。这里的两枚测试可相互独立，若只留同一列，则非负性已由原来的半正定性得到，不足以检验三个球壳。

## 平移和转动平均

将 $S(a,a;\cdot,\cdot)$ 表为正测度 $\mu(dy,dy')$，见[取正测度](compact.md#两次消去后的有号测度)。在开盒内取非负光滑紧支权 $\zeta$。置
$$
        \int k(z)\,dM_r(z)=p^{-1}
                \int \zeta(y) k((y'-y)/r)\,d\mu(y,y').
$$
对每个固定 $L$，有
$$
               M_r(B_L)\le C p(4Lr)/p(r)
$$
常数与 $L$ 无关，只要求 $r$ 按 $L$ 充分小。确实用半径 $2Lr$ 的小球覆盖相距至多 $Lr$ 的点对，总共只须 $O((Lr)^{-3})$ 份；球对质量由[两次报告 (7)](four.md#一条光滑大窗)至多 $C(Lr)^3p(4Lr)$。因此可取子列使 $M_r$ 在紧支连续测试上收敛到 $M_*$。由 (1) 和径向递减，$M_*(B_L)\lesssim\int_{B_L}\mathcal G$，先放宽半径再取极限即可。$\mathcal G$ 仍是正 Yukawa 混合，由 Laplace 变换的局部取限得到；在 $|x|\le1$ 的积分为一。

对连续紧支的 $f,h$，直接变量替换得
$$
       q^{-1}\int\zeta(x) S(a,a; f_{x,r},h_{x,r})\,dx
                   \longrightarrow \int dM_*(z)\int f(u)h(u+z)\,du .
                                                                    \tag{7}
$$
在换元后把 $\zeta(y-ru)$ 换成 $\zeta(y)$，只须上一段质量界中给 $\zeta$ 换上稍大的光滑包络，费用 $O_{f,h}(r)$。由 (6)，$M_*$ 作为差核满足[三壳的双线性检验 (2)](shell.md#设定与结论)。再把 $M_*$ 按空间转动平均，仍有此检验，因为 $\mathcal G$ 径向，或直接用径向报告和径向的两列。由[三壳结论 (3)](shell.md#设定与结论)以及 (1) 末行，转动平均为零。$M_*$ 非负，故它本身为零。

于是任一固定非负光滑内测试 $f$ 在 (7) 取 $h=f$，左端趋零。可以把球心平均去掉，因为
$$
                     q^{-1} S(a,a; f_{x,r},f_{x,r})
$$
是非负的一致 Lipschitz 函数。把球心的移动同时反向挪给两根 $a$，每个差商都受固定光滑大窗上控；固定局部一对后对另一对作 Cauchy，再用 (5) 首式于支配大窗即可。取 $f$ 覆盖半径 $L$ 球，得到 (3)。

最后由 (5)、(3)，对 $b_x(y)=\chi(y)\psi((y-x)/r)$ 有
$$
  S(a,a;b_x,b_x)+|A(aa;b_x b_x)|=o(r^3 p(r)).
$$
确实 $A(aa;b_x b_x)+S(a,a;b_x,b_x)=2S(a,b_x;a,b_x)$，其右侧平方由 $4S(a,a;a,b_x) S(b_x,b_x;a,b_x)$ 控制。第一因子为 $O(r^3)$，第二因子按 (5) 为 $o(r^3 p(r)^2)$。积分并按[折回磁谱](projection.md#折回磁谱)取系数，即得 (4)，第二个式子可另选一份 Fourier 变换在单位球内有正模下界的 $\psi$。

(3) 没有将内窗自身的亏损改进到比 (2) 更小的幂。它去掉的是两根腿在内、两根腿在外时可能达到磁核同阶的接触项。
