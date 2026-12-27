# 热质量和三向磁密度同时增大时的终点积分

**研究引理，推导待复核。** 用[两高度有效密度](hotstop.md)的 $r,t,h,m,L,V$ 和原 GG 处方。令 $a=a_h\asymp r^{4/3}$，$g=g_h$，$\ell=\ell_h$，$\nu=5^{N-h}$，$n$ 为终点环面格步边长。给定三向整数周期 $K=k$，以物理单位写
$$
            B_n=k/(na)^2,\qquad |B_n|\le C_* r^{-2},
                   \qquad \mu_n=(2\pi/e)a^{3/2} B_n .
$$
对 $X=g^{-1}\arg U(\partial\square)$ 按星号取方向，令 $\mathcal V_k$ 为
$$
          \operatorname{mean} X=\mu_n,\quad
          \|X-\mu_n\|_\infty\le C_0\ell^{11/2},\qquad
                                \|Z\|_\infty\le\ell^2 .
$$
取 $C_0$ 充分大。此域包含于 $\mathcal W_h$，在周期 $k$ 的开闭分支上按圆周键 Haar 与标量 Lebesgue 积分。

## 结论

写
$$
              I(k)=\int_{\mathcal V_k}
                        \exp[-V_h^0(Z,U)-t S_h(Z,U)/(2e)]\,dZ\,dU .
$$
有
$$
    \boxed{\quad
        -\frac1V\log\frac{\mathbb P_t(K=k)}{\mathbb P_t(K=0)}
                   =-\frac1V\log\frac{I(k)}{I(0)}
                                      +O(r^{-8/3}L^C).
     \quad}                                                         \tag{1}
$$
这里概率中未预先删掉任何失败事件。

给定允许的 $U$，按[小曲率终点的细角提升](../localcost/lift.md#细角及局部代表)取最细圆周联络 $A$。$\mathfrak M_h(X)=\|\Pi_h X\|_2^2/2$ 为折叠前的 Maxwell 最小能量。设
$$
             d_0=t a^2+g^2,\qquad
      (Z,K_A(d_0)Z)=\min_u\left[
       (u,(\mathcal L_A+d_0/\nu^2)u)
                      +\alpha_\nu\|Z-\sqrt{\nu}p_\nu u\|^2\right].
$$
其中 $p_\nu$ 采用同一层树相位，$\alpha_\nu$ 为[软钉强度](../localcost/lift.md#结论)，按复向量内积。则有与 $U$ 无关的常数 $c$ 使
$$
 \boxed{\quad
   -\log\int_{\|Z\|_\infty\le\ell^2}
                       e^{-V_h^0-t S_h/(2e)}\,dZ
       =c+\mathfrak M_h(X)+\log\det_{\mathbb C}K_A(d_0)
                                    +O(V r^{-8/3}L^C) .
     \quad}                                                         \tag{2}
$$
两式都按每个 $N>m$ 充分大共同容许环面、$r$ 足够小读取。常数对所用参数段一致。

## 指定三个整数周期

使用[指定周期的正窗口 (1)](../localcost/atom.md#结论)的证明。该处原陈述在固定质量紧段，此处说明改变。首先 $t\ge0$ 使[理想标量的正半轴界](../guard/half.md#结论)和[分离盒联合矩](../guard/sparse.md#用理想读数返回正半轴)都能使用。对固定周期用[与零周期的半径比较](../localcost/atom.md#指定周期下的理想标量)，只用同质量的一对副本。
零周期概率的下界只需固定 $r,t,N$ 先送体积。整数平移标量时，最细额外站项的系数 $t\epsilon^2$ 有界，送入中心小格也不增加很大模长的这项代价。故在该文记号中，起始代价 $\delta_N$ 仍至多 $Ce^{-c\ell_h^2}$。

所有 $j\ge h$ 都有 $a_j^{3/2}|B_n|\le C$。在[同层面惩罚 (4)–(6)](../localcost/atom.md#同一事件内的面惩罚)中，实际需要的每层对数密度误差可取
$$
           \eta_N=0,\qquad
           \eta_j=
             \begin{cases}
                 C a_j^2, & m\le j<N,\\
                 C r^{-8/3}L^C, & h\le j<m .
             \end{cases}                                           \tag{3}
$$
上段用[高处小参数和稳定性](action.md#任意固定的质量增量与锐窗)，下段用[一次热插入的密度 (1)](hotstop.md#结论)。核对如下。

* 除最细层外，取密度的原表、中间试探表和修复表的实际面都在 $C\ell_j^6$，标量在 $\ell_j^2$，故用得上 (3)。更粗的理想标量核保持原样。
* 当 $j<m$，保留原折叠 Maxwell 核与中心 $V_j^0$ 的余项。新增的 $t C_j^\flat/(2e)$ 站项为 $o(1)$，改变一枚键只可能影响 $O(\ell_j^3)$ 枚。故[非 Maxwell 部分的变化](coarseform.md#能量之差)仍至多 $C\ell_j^7$ 乘记录数。

* 同层试探和回修后重新落回 $\Omega_j$，故吸收的条件面惩罚仍是每物理体积 $C(\eta_j+e^{-c\ell_j^{5/4}})$。吸收系数是仅由多阈值选择给出的 $C\ell_j^{-\beta}$，不乘 $\eta_j$。这里允许误差随 $r$ 增大，只需在取密度比的两端各支付一次。按[一步下降](../localcost/atom.md#降到终点)，得到
    $$
                     \delta_{j-1}\le\delta_j+
                              C(\eta_j+e^{-c\ell_j^{5/4}}).
    $$

因 $m-h=O(L)$，相加得到所需全成功概率至少 $\exp[-C V r^{-8/3}L^C]$。对 $k$ 和零各用一次该下界，再在成功后的正积分用 (3) 的终点行。两边常数相消，证明 (1)。

## 质量留在磁核里面

按[小曲率终点的标量二次项 (3)](../localcost/lift.md#标量二次项和作用余量)，
$$
       V_h^0=c_0+\mathfrak M_h(X)+\tfrac12(Z,K_A(0)Z)
                                      +O(n^3 g^2\ell^C).
$$
令 $u_A(Z)$ 是 $K_A(0)$ 定义中的最小点。则
$$
           \left.\frac{d}{dd}(Z,K_A(d)Z)\right|_{d=0}
                                =\nu^{-2}\|u_A(Z)\|^2 .
$$
最小点为 $(\mathcal L_A+\nu^{-2}\alpha_\nu P_\nu)^{-1} \alpha_\nu\sqrt\nu\,p_\nu^\ast Z$，$P_\nu=\nu^3 p_\nu^\ast p_\nu$。由[磁块软钉隙](magnetic.md#跨层极小化)，$\nu^{-1}\|u_A(Z)\|\le C\|Z\|$。
在该逆中加 $d/\nu^2$ 后相同界成立。沿 $d$ 再微分一次，逆的导数为 $-\nu^{-2}$ 乘逆的平方，故在 $0\le d\le1$，$K_A(d)$ 的二阶导数算子范数一致有界。

另一方面，在所述终点域内有
$$
   \frac{S_h}{e a^2}
           =\nu^{-2}\|u_A(Z)\|^2+O(n^3 g\ell^C).
                                                                    \tag{4}
$$
说明此精度。按[层数据的热插入 (5)–(7)](../gauge/mean.md#插入的层数据展开)，每个 $q$ 在自己的径向表中读取，归一后保留
$\nu^{-3}\sum_{x\prec q}|(W_\nu Z)(x)|^2$
只损失 $O(g\ell^C)$。$W_\nu$ 是在零角、零质量的软钉最小点乘 $\sqrt\nu$。同一小实表的 $O(g\ell^C)$ 键角下，最细块平均平方值相差至多 $O(g\ell^C)$，由[小数据解的标量导数](../diagonal/insertion.md#定义与场界)即可。其线性标量解为用同一 Maxwell 最小提升的磁性软钉最小点，经典负质量改动只损失 $O(a^2\ell^C)$。

再将这一小实表换成实际 $A$。与[细角及局部代表](../localcost/lift.md#细角及局部代表)相同，在 $q$ 周围 $R=C_1\ell$ 个格步内对齐相位，固定 $C_1$ 后使折叠半径远大于 $R$。两种实提升的键差乘 $\nu$ 至多 $C e^{-cR}$，块相位差同阶。由带钉逆的指数局部性，对齐后的解在 $q$ 下方的 二阶范数差除以 $\nu$ 后至多 $C\ell^C e^{-c'R}$。
具体可在相合球中间加一枚切口，$|\nabla\psi|\le C/\nu$。对解的差取带钉预解式，过渡带源由到 $q$ 的指数尾吸收。内区算子差相对
$\|\nabla_A u\|^2+\nu^{-2}\|u\|^2$
的型界为 $O(e^{-cR})$，块树相位沿总长 $O(\nu)$ 的路比较。每个单位粗站的右端在此能量范数的对偶中有界，由 $\sqrt\nu\|p_\nu\|=1/\nu$ 即知。故[局部磁核的截止比较](magnetic.md#远离核心时的局部核)在压回粗核之前也给上述二阶范数估计。提高 $C_1$ 后，对热项所用精度足够。逐胞相加证明 (4)。

所以在 (2) 左侧指数中将全部标量项换成 $\tfrac12(Z,K_A(d_0)Z)$，误差至多
$$
       C n^3\ell^C \left(g^2+t a^2 g+(t a^2+g^2)^2\right)
                              \le C' V r^{-8/3}L^{C'} .
$$
其中 $g^2$ 也支付 $d_0$ 中人为增加的微小正质量。此处 $t a^2=O(r^{2/3})$，而每粗站容许误差为 $O(r^{4/3}L^C)$，不能直接丢掉标量质量。

最后由先消粗变量的 Schur 公式，
$$
       K_A(d_0)^{-1}
          = \alpha_\nu^{-1} I+
                 \nu p_\nu(\mathcal L_A+d_0/\nu^2)^{-1}p_\nu^\ast .
$$
其对角在足够大周期上有共同上界，由带正质量的磁 Green 核逐元受零场支配，再在同一 $\nu$ 块求和。又 $0\le K_A(d_0)\le\alpha_\nu I$。故[圆盘的整数平移估计](../localcost/lift.md#小正质量及圆盘截断)给去除标量截断的每站对数误差至多 $C e^{-c\ell^2}$。两实分量积分即得 (2)。
