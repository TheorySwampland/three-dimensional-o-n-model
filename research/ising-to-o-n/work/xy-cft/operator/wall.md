# 两张真壁之间逐荷的秩一逼近

**原格推导，待复核。** 取三维最近邻零场自由 XY、$\beta_\chi$。前两节仅需[标准柱曲率上界 H](../../os/vector/twist.md)，允许在原图任意删弱边。核心是把[模板首荷的二次余项](../report/wire.md)用在**背向各删一刀**的图。这样得到的 Hilbert–Schmidt 估计可直接在同一张图、任意多道同心壁之间相乘。

## 两个删边权

取 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$S_r=\partial Q_r$，也用 $S_r$ 表整张壁上的真角表，$p_r$ 为其边缘。分别在 $4r$ 和 $\lfloor r/2\rfloor$ 处删穿界边，所得壁边缘相对 $p_r$ 的密度写为 $u_r,v_r$。$r$ 取正整数。实或复空间
$$
          H_r=L^2((u_r/v_r)\,dp_r),\qquad
          H_r^*=L^2((v_r/u_r)\,dp_r)
$$
按真实概率 $p_r$ 作对偶配对。$R\ge128r$ 时记
$$
      K_{rR}=\frac{dp_{r,R}}{dp_r\,dp_R},\qquad
      T_{rR} f=E[f(S_r)\mid S_R] .
$$
由[两次拆边的格点部分 (1)–(4)](../smoothing/collar.md#两次拆边的同点相乘)，
$$
   u_r,v_r\ge c,\qquad E u_r=E v_r=1,\qquad E u_r v_r\le C,\qquad
   K_{rR}(x,y)\le C u_r(x) v_R(y).                                  \tag{1}
$$
壁用单层即可，因给定它便分隔两道切口，和厚环有同一正比例间隙。可先在包含 $Q_{4R+1}$ 的有限自由图工作，各删弱图的比较常数均由 H 上盖。固定几何送自由穷竭时，删去有限键只作局部有界重权，壁上有限维密度也收敛。后一事实可先条件于内部和外部的邻层，固定壁的条件 Gibbs 密度为邻层与壁取值的连续函数，且一致有界、严格正。

自旋同时转动 $\theta$ 时乘 $e^{\mathrm i j\theta}$ 的子空间记为 $H_r^{(j)}$。令 $T_{rR}^{(j)}$ 为 $T_{rR}$ 限制到这部分，$\tau_j$ 为把 $S_r,S_R$ 各锁为一枚自由角后角差的第 $j$ 谐波。$\tau_j$ 只看两壁之间。对 $j\ge1$ 有
$$
 \boxed{\begin{aligned}
  \|T_{rR}^{(j)}\|_{\rm HS}&\le C\tau_j,\\
  \inf_{\operatorname{rank}D\le1}\|T_{rR}^{(j)}-D\|_{\rm HS}
                &\le C\frac{\sqrt{\tau_{2j}\tau_2}}{\tau_j},\\
  \|\wedge^2 T_{rR}^{(j)}\|_{\rm HS}
                &\le C\min(\tau_j^2,\sqrt{\tau_{2j}\tau_2}).
 \end{aligned}}                                                       \tag{2}
$$
若 $\tau_j=0$，转移为零。还可把第二行换为 $C\tau_2/\tau_1$ 而将空间改成**第一色共同反号奇、第二色共同反号偶**的实空间。这里 $\tau_1>0$。任意端点支撑在各自壁的背面时，可先给定相应壁取条件平均，(2) 控制各种端点函数组成的二阶子式。端函数的代价是内端预测的 $H_r$ 范数及外端预测的 $H_R^*$ 范数，均不超过各自上确界的常数倍。

## 背向删边

略记 $K=K_{rR}$。两端每端指定一点作根角，消去各自根角后的形状记为 $a,b$。$K$ 对根角差的第 $j$ 项记为 $K_j$，含复相位，选定使之在积分时作用于第 $j$ 荷输入。由[轨道模界 (2)](../wire.md#两张角表的共同转角)，$|K_j|\le\tau_j K_0$。$K_0$ 也满足 (1) 的上界，因 $u_r,v_R$ 都不变。任意核 $L$ 按 $dp_r$ 积分所得算子的平方 Hilbert–Schmidt 范数为
$$
              \int |L|^2\frac{v_r u_R}{u_r v_R}\,dp_r\,dp_R .
$$
与 (1) 合用即得 (2) 首行。两壁间插入有界函数时，未分荷的范数仍至多为其上确界的常数倍，由 $|L|\le\|F\|_\infty K$ 即得。

现在**删去内壁里面和外壁外面的两道切口**，具体为 $\lfloor r/2\rfloor,4R$。所得壁联合律为
$$
          dp'_{r,R}=Z^{-1} v_r(x) u_R(y) K(x,y)\,dp_r\,dp_R.
$$
因为给定两壁后，两组被删键所在区域彼此独立，且各自只看本侧壁。由 (1)，$c\le Z\le C$，锁角谐波完全不变。写 $dp'_r=f\,dp_r,\ dp'_R=g\,dp_R$，$f,g$ 各自转角不变。故删边图对自己的真实边缘积的密度各项为
$$
                K'_j=\frac{v_r u_R}{Zfg}K_j .
$$
由[双角 Gram 式 (1)](../report/wire.md#任意模板与两端接线)，对某个秩一核 $D'_j$ 有
$$
 \int\frac{|K'_j-D'_j|^2}{K'_0}\,dp'_r\,dp'_R
       \le 2\frac{\tau_{2j}}{\tau_j^2}(1-1/K'_0(0,0))
       \le C\frac{\tau_{2j}\tau_2}{\tau_j^2} .                       \tag{3}
$$
$K'_0(0,0)$ 在两份全齐形状上读取。末步用[正交固定 (5)](../report/wire.md#正交固定只计二荷)。当 $\tau_1>1/4$ 时亦有 $1\lesssim\tau_2$，由[双份 Ginibre](../../infrared/charged.md#证明)的 $\tau_2\ge\tau_1^4$ 即可。

取 $D_j=ZfgD'_j/(v_r u_R)$，仍是秩一。代入 (3)，左端变为
$$
          Z^{-1}\int\frac{|K_j-D_j|^2}{K_0}\,v_r u_R\,dp_r\,dp_R .
$$
以 $K_0\le C u_r v_R$ 得到 (2) 第二行。前两行相乘给第三行，因为首个以外奇异值的平方和不超过秩一误差平方，外幂的平方范数恰为各异指标对的平方乘积之和。

实空间只留第 $\pm1,\pm3,\ldots$ 荷。对 $\pm1$ 两项，$D_1$ 的两个因子分别是本端根角相位乘另一端全齐时的首荷系数，再乘转角和共轭不变的实密度。每份因子在第二色共同反号时变成其复共轭。因此 $D_1+\overline{D_1}$ 限制到第二色偶部后只留两实部的乘积。其余奇荷按首行和[角谐波比](../../os/terminal.md#两个方向的比较)合计至多 $C\tau_1\tau_2$，因本几何的相对曲率有界，$\tau_1\le1-c$，见[四分之一转](../screen/even.md#四分之一转)。这证明实空间的说法。交换两色当然也成立。

## 用实际的两枚磁腿作投影

现回到全格无删弱的图，另假设[非零全格距磁极限 W](../normalization.md)。记 $a_r^2=G(r e_1)$，$b_r^2=E z_0^2\bar z_{r e_1}^2$，正规变化指数对 $a,b$ 分别为 $-\Delta,-D$，$D=D_2>2\Delta$。在前述第一色实空间，固定远腿 $y$，$|y|_\infty\ge 128R$，置
$$
 \begin{aligned}
    m_r&=a_r^{-1}E[s_0^1\mid S_r],&
    \ell_r(f)&=\frac{2a_r}{G(y)} E[f(S_r)s_y^1],&
    V_{rR}&=\frac{a_r}{a_R}T_{rR}.
 \end{aligned}
$$
则
$$
   \ell_r(m_r)=1,\qquad V_{rR}m_r=m_R,\qquad \ell_R V_{rR}=\ell_r .
                                                                    \tag{4}
$$
这些是原格分隔恒等式。特别地，余项 $B_{rR}=V_{rR}-m_R\ell_r$ 在不同壁之间严格复合，$B_{tR}B_{rt}=B_{rR}$。

令 $L(r)=C(\log(2+r))^C$，若另有[固定剂量正场检验 U](../winding/replace.md)可取 $L(r)=C$。对某个 $c_0>0$，
$$
   \boxed{\qquad
     \|m_r\|_{H_r}\le C,\quad
     \|\ell_r\|_{H_r^*}\le L(r),\quad
     \|B_{rR}\|_{\rm HS}\le L(R)(r/R)^{c_0}.
         \qquad}                                                     \tag{5}
$$
$L$ 的常数和幂可统一增大。尤其 W、H 下，倍率 $R/r\ge(\log(2+R))^{A}$，$A$ 充分大时，最后一项可改为 $C(r/R)^{c_0/2}$。

第一项由[全正一臂](../crown.md)与任意外角比较。第二项对给定 $S_r$ 后的 $s_y^1$ 取相同对齐上界，按[小盒换端 (4)](../smoothing/exchange.md#远端含任意接线)为 $L(r)G(y)/a_r$，使用[对数幂剂量](../fractal/series.md#小盒接触及两阶接线)，U 下直接用[固定剂量换端](../winding/replace.md)。二者都先给上确界，因而给相应的加权范数。

由[两阶接线 (1)](../channel/mesoscopic.md#接线的二次谐波)及同一对数幂改进，
$$
                \tau_1\asymp_{L(r)} a_R/a_r,\qquad
                \tau_2\le L(r)b_R/b_r .
$$
第一式指下界有绝对常数，上界乘 $L(r)$。U 下两式均直接在该证明使用固定剂量。于是 $\|V_{rR}\|_{\rm HS}\le C L(r)$，由 (2) 实版有秩一 $D'$ 使
$$
      \|V_{rR}-D'\|_{\rm HS}
             \le C L(r)\frac{b_R/a_R^2}{b_r/a_r^2}
             \le C L(r)(r/R)^{D-2\Delta-\epsilon}
$$
对任意固定 $0<\epsilon<D-2\Delta$ 成立。

最后避免逐段重新选择奇异向量。对 $V=V_{rR}$，有
$$
    B_{rR} f
          =(\ell_R V m_r)V f-(\ell_R V f)V m_r .
$$
将两项的 $V$ 全换成 $D'$ 时式子为零。两次望远镜，按 Hilbert–Schmidt 范数估计得
$$
 \|B_{rR}\|_{\rm HS}
       \le 2\|\ell_R\|\|m_r\|
               (\|V\|_{\rm HS}+\|D'\|_{\rm HS})\,\|V-D'\|_{\rm HS}.
$$
用上式并增大 $L$ 即得 (5)。此处只有 $m,\ell$ 的选择使用无删弱的全格模型。(2) 本身对所有删弱图同时有效。若某份不完整图上另有归一的真磁腿对满足 (4) 及两端范数上界，同一子式证明直接保留那些上界。若这对腿的二点过小，不能无代价除回。
