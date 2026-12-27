# 给粗糙标记放大一个小盒

**研究推导，待复核。** 在[宽纪录的复场协方差](wide.md)上，允许标记在一个小盒放大。放大的上限由该盒在总四阶亏损中承担的行质量决定。另将第一枚自由点限制在任意集合中，平方和先得到集合体积加幂小量。两项合用，可删去粗糙标记在第一枚自由点附近的部分。

## 记号及结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录，取[大盒的磁列](../forecast/spaced.md#结论) $Y$、$K v=v>0$、$\|v\|_2=1$、$A=K\otimes I_N$ 及 $\eta^4=1-\mathbb E(v^\top Y^1)^4/3$。写
$$
  T_l=\left.\partial_z^{\otimes l}\right|_0
             \mathbb E\exp\{z^\top Y-z^\top A z/2\},\qquad
  T_{k,j}(F)=T_{k+j}[F_1,\ldots,F_k,\cdot^{[j]}].
$$
$k$ 固定非负，$j\ge1$ 任意。$F$ 是一列 $k$ 根确定的复色窗，$|(F_b)_i|\le v_i$，允许逐格换号换色。自由的 $j$ 枚磁腿在整盒取全部位置及颜色的计数二范数。置
$$
       n=R^3,\qquad L=\log(1/\eta),\qquad
       |I|_R=\#I/n,\qquad d_{xy}=(1+|x-y|_\infty)/R .
$$
取充分小的固定 $0<\lambda<1/10$，$\delta=\eta^\lambda$。有 $C>1,\ a>0$ 与 $k,j$ 无关，使
$$
 \boxed{\quad
  \begin{aligned}
    \|\mathbf1_{\{x_1\in I\}}T_{k,j}(F)\|_{\rm HS}
        &\le C_k C^{j+1}\sqrt{j!}\,\eta^k L^{2k}
                                  (|I|_R^{1/2}+\eta^a),\\
    \|\mathbf1_{\{\min_{b<c}d_{x_b x_c}\le\delta\}}
                    T_{k,j}(F)\|_{\rm HS}
        &\le C_k C^{j+1}\sqrt{j!}\,\eta^{k+a}.
  \end{aligned}
    \quad}                                                          \tag{1}
$$
$x_1,\ldots,x_j$ 是自由点，$I$ 任意。最小值在空集上取正无穷。

将盒割成边长 $\asymp R\delta$ 的格胞 $B$，末段过短就合并。$E_B$ 取 $B$ 的 $2R\delta$ 邻域与盒的交。在 $x_1\in B$ 处，将每根标记都换成 $F_b\mathbf1_{E_B^c}$，得张量 $\widetilde T_{k,j}(F)$。这里的切口只随胞改变。则缩小 $a>0$ 后有
$$
       \boxed{\qquad
           \|T_{k,j}(F)-\widetilde T_{k,j}(F)\|_{\rm HS}
                    \le C_k C^{j+1}\sqrt{j!}\,\eta^{k+a}.
             \qquad}                                                \tag{2}
$$
三式均不要求 $I$ 或 $F$ 有正则性。

## 对角换窗

用[两对变量](../summable/average.md#两对变量的正性) $S$。取 $E=E_B$，令 $u=v\mathbf1_E$，
$$
     M_E=S(v,v;v,u),\qquad
     t_E=\min\{\eta^{-b},(\eta^4/M_E)^{1/4}\},\qquad
     w=v+t_E u .
$$
$M_E=0$ 时第二项取正无穷。$0\le M_E\le\eta^4$，且 $\sum_B M_{E_B}\lesssim\eta^4$，因 $S(v,v;v,\cdot)$ 在非负列上非负，各邻域重叠次数有界。$b>0$ 固定且充分小。

对 $w$ 有
$$
       \eta^4\le S(w,w;w,w)\le \eta^4+C t_E^4 M_E\lesssim\eta^4 .
                                                                    \tag{3}
$$
下界由非负同窗的单调性。上界中，$S(v,v;u,u)\le M_E$，同理 $S(u,u;v,u),S(u,u;u,u)$ 均至多 $S(u,u;v,v)$。交错项
$|S(v,u;v,u)|^2\le S(v,v;v,u)S(u,u;v,u)\le M_E^2$，用另一对为 $v,u$ 时的半正定性。这就控制了展开的每项。

令 $p=Kw,\ V=w^\top K w$。取固定 $1<r<3/\rho$，令 $b<\lambda(3-r\rho)$。由 $k_{il}=K_{il}/(v_i v_l)\lesssim d_{il}^{-\rho}$ 及 $\mu_i=v_i^2\asymp1/n$ 有
$$
       \sup_i\sum_{l\in E}\mu_l k_{il}^r\lesssim\delta^{3-r\rho}.
$$
故 $p\asymp v,\ V\asymp1$。按[一次正对角变换](window.md#一次正对角变换)，置
$$
   D_{ii}=\sqrt{w_i/p_i},\qquad
   Y'=D Y,\qquad K'=D K D,\qquad v_i'=\sqrt{w_i p_i/V}.
$$
有 $K'v'=v'$，$\|v'\|_2=1$，$v'^\top Y'=w^\top Y/\sqrt V$。新亏损四次根 $\eta'\asymp\eta$ 由 (3) 得到。新行核 $K'_{il}/(v_i'v_l')=V K_{il}/(p_i p_l)$ 的 $r$ 阶矩对测度 $(v_l')^2\lesssim(1+t_E\mathbf1_E(l))\mu_l$ 仍逐行有界。这正是 $b$ 的选取。无需假定 $D$ 一致有界。

给原坐标取任意复场 $|h_i|\le c w_i/\eta$，$c>0$ 充分小。在新坐标中场为 $D^{-1}h$。由[宽纪录的有限图结论 (2)](wide.md#结论)及 $\|D^{-1}\|_{\rm op}\lesssim1$，回到原坐标有
$$
 \begin{gathered}
   \|m(h)-Ah\|_2+\|\Sigma(h)-A\|_{\rm HS}\lesssim\eta^{a_0},
       \qquad a_0>0,\\
                    \sup_i\sum_l|\Sigma(h)_{il}|\lesssim1.
 \end{gathered}                                                       \tag{4}
$$
后式在每个颜色块上使用。对 $|x_i|\le v_i$ 有 $|(D^{-1}x)_i|\lesssim v_i'$，故[小复域的逐点界](wide.md#零场及小复域的准备)使
$|(\Sigma(h)x)_i|\lesssim (D^{-1}v')_i\asymp v_i$。对每行取合适相位即得。这里的 $a_0$ 只依赖 $r$ 及统一行矩常数等，可先按 $b\le\lambda(3-r\rho)/2$ 统一取得，不随 $b$ 继续缩小。也允许 $w=v$。

## 带一条误差箭的积分

取 $U=(-\mathrm iY^1,Y^\perp)$，在 $U$ 中沿实闭锥方向 $G$，$G_i^1\ge|G_i^\perp|,\ |G_i|\le C_0 w_i$，加场 $s G$，实 $|s|\le c_1/\eta$。$C_0$ 固定，$c_1$ 充分小。归一表有实稳定逼近，因这是[实锥](../../continuity/cone-source.md#实铁磁图)中的实平移。先对 $\sqrt n\,U$ 以该表自己的均值、协方差作 Wick 排序。在固定闭锥基中计算读数。以 $d\nu$ 为每点质量 $1/n$ 的体积测度，取
$$
    D_0(x,y)=d_{xy}^{-\rho},\qquad
    E_0(x,y)=n\,\|(\Sigma(h)-A)_{xy}\|_{\rm HS}.
$$
$h$ 是将 $sG$ 换回原物理坐标后的场。闭锥基上实际协方差的模逐项受 $C(D_0+E_0)$ 控制，由 (4)
$$
       \sup_x\int E_0(x,y)\,d\nu_y\lesssim 1,\qquad
                   \|E_0\|_{L^2(\nu^2)}\lesssim\eta^{a_0}.
$$

沿[互选近对的块展开 (3)](../forecast/weight.md#在新测度下消去近对)，该处的换权函数取一。将 $j$ 阶 Wick 词的期望平方上控为箭头图之和，图数至多 $C^j j!$。每顶点一根出箭，权为 $D_0$ 或 $E_0$。确切地，对每个二圈先用 $(D_0+E_0)^2\le2D_0^2+2E_0^2$，$D_0^2$ 的一根箭按[同时改权](../forecast/weight.md#同时改变二圈的两份权)转给同距以内的第三点。因此留下的二圈只有 $E_0^2$。去掉其余位置限制，但保留所求的 $x_1\in I$ 或一对位置接近的条件。$j=1$ 时按实际中心作排序的期望直接为零。

每张带有 $E_0$ 的图，即使不加位置限制，积分也至多 $C^j\eta^{a_0}$。

* 若误差箭在圈上，先按一次行和删去入树。长度二用误差平方和。长度至少三用三份三阶 Schatten 范数及其余算子范数，其中一份取误差箭。$D_0$ 的三阶 Schatten 范数一致有界，见[逐壳估计 (2)](../forecast/weight.md#换测度)，误差箭的三阶范数至多其 Hilbert–Schmidt 范数。
* 若所有圈上均只有 $D_0$，指定任一条误差箭。按行和删去入树，但保留该箭至圈的定向路。第一步积去误差箭的起点，所得函数的 $L^2(\nu)$ 范数至多 $C\eta^{a_0}$，其后各步在同一空间作算子收缩，至多乘固定常数。纯几何圈在任一顶点的单点密度至多 $C^j$。事实上在该处固定位置，把差核在盒直径外截断，三根边用 $L^{3/2}$、其余用 $L^1$ 作 Young 卷积，因 $3\rho/2<3$ 而一致有界。最后对圈上这一点用 Cauchy 即得。

只含 $D_0$ 时全部圈长至少三。固定第一点后，从所在连通分量的圈朝该点作卷积，其余入树按行和控制。故该点的密度至多 $C^j$，在 $x_1\in I$ 时另得 $|I|_R$。对某两点距离至多 $\delta$ 的条件，取 $q>1$ 使 $q\rho<2$。全图的 $q$ 次幂积分仍至多 $C_q^j$，因同一计算可以用于 $D_0^q$。Hölder 给额外的 $\delta^{3(1-1/q)}$。枚举位置对只须将基数增大。

## 固定标记数

用原始坐标。对一根 $F$ 定义
$$
    V_j(s)=\left.\partial_z^{\otimes j}\right|_0\mathbb E
       \exp\{(s F+z)^\top Y-(s F+z)^\top A(s F+z)/2\}.
$$
先取 $F$ 为上一节 $G$ 换回物理坐标的标记。对 $V_j(s)$ 施加下列三种位置限制之一，记作 $\mathcal P$，另列出相应的代价 $H$，其中 $a_1>0$ 在各行分别取小。
$$
 \begin{array}{c|c}
        \mathcal P&H\\ \hline
    \text{不限制}&1\\
    x_1\in I& |I|_R^{1/2}+\eta^{a_1}\\
    \min_{b<c}d_{x_b x_c}\le\delta&\eta^{a_1}
 \end{array}
$$
在实 $|s|\le c_1/\eta$，有
$$
           \|\mathcal P V_j(s)\|_{\rm HS}
                        \le \sqrt{j!}\,C^{j+1} H .                  \tag{5}
$$
确实从密度坐标及 $\nu^j$ 的平方积分恢复到计数范数正好把每腿 $\sqrt n$ 去掉。由上节已得按真实均值和协方差排序的式子。改用 $sAF,A$ 排序时，母函数补入 (4) 的两份误差指数。含至少一份误差时无需任何位置限制，单份张量二范数已有幂小量。和[近碰撞估计](../forecast/collision.md#二圈的几何限制)收尾相同，若有 $l$ 枚单点和 $m$ 对，余 $j_0=j-l-2m$ 枚用原始 Wick 词，则
$$
             \frac{j!\sqrt{j_0!}}{j_0!\,l!\,2^m m!}
                       \le C^j\sqrt{j!}.
$$
最后 $V_0(s)$ 一致有界，因在换窗后的坐标中 $|D^{-1}F|\le C v'$ 逐点成立，用[单层的各阶有号估计](../continuation/response/ising.md#单层与实场)及 $\eta'\asymp\eta$ 即可。

在 $|s|\le 2c_1/\eta$ 的复盘中，按[交错大圆 (1)](../forecast/dense.md#结论)有
$\|V_j(s)\|_{\rm HS}\le\sqrt{j!}\,C^{j+1}\eta^{-j}$，可先缩小 $c_1$。这里在原坐标用大圆，标记的二次项有界，四阶亏损为 $O(\eta^4)$ 由 (3) 和极化给出，且 $\|AF\|_2\lesssim1$ 因 $Kw\lesssim v$。故该页对标记的条件全部满足。按[实区间取系数 (3)](../forecast/interlace.md#从实区间取固定系数)有
$$
   \boxed{\qquad
     \|\mathcal P T_{k,j}(F_1,\ldots,F_k)\|_{\rm HS}
            \le C_k C^{j+1}\sqrt{j!}\,\eta^k L^{2k} H ,
        \qquad |(F_b)_i|\le w_i .
       \qquad}                                                       \tag{6}
$$
具体地，先对同一锥标记取固定阶导数，实区间按 $H$ 作估计，截断度数取 $C(k+j+1)L$ 使尾部比 $\eta^{a_1}$ 小即可。再于时间方向 $w$ 的小实邻域按[闭锥极化](../forecast/palette.md#同一根场的全部次数)读出各根复窗。此处 $C$ 不随 $k$ 改变，因 $j$ 的固定次多项式可用 $C_k2^j$ 支付。取 $w=v$ 即得 (1)，次式将 $L^{2k}$ 吸收到稍小的幂内。

## 去掉局部标记

固定 $k\ge1$，在每个 $B$ 上按标记槽逐一替换。差的每项有一枚标记限在 $E_B$，将它乘 $t_{E_B}$ 后用 (6)，取 $I=B$。于是
$$
 \frac{\|T_{k,j}(F)-\widetilde T_{k,j}(F)\|_{\rm HS}^2}
        {C_k C^{2j+2} j!\,\eta^{2k}L^{4k}}
   \lesssim
       \sum_B t_{E_B}^{-2}(|B|_R+\eta^{2a_1})
      \lesssim \eta^{2b}+\delta^{3/2}+\delta^{-3}\eta^{2a_1}.
$$
最后一步用 $t_{E_B}^{-2}\le\eta^{2b}+\sqrt{M_{E_B}/\eta^4}$，各胞体积 $O(\delta^3)$，胞数 $O(\delta^{-3})$，以及 $\sum_B M_{E_B}\lesssim\eta^4$。

上式中 $x_1\in I$ 一行的 $a_1$ 可只按 (4) 的 $a_0$ 选取，**不使用近碰撞一行的幂**。因此先固定 $r$ 及行矩的统一界，再选 $0<\lambda<1/10$ 足够小使 $3\lambda<2a_1$，最后取 $0<b\le\lambda(3-r\rho)/2$。便得 (2) 及 (1)，两式可共用缩小后的 $a$。
