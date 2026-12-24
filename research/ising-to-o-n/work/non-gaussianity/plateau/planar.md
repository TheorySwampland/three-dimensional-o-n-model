# 异侧两个 Laplace 与一个局部二荷的高次反射界

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态。先送偶周期盒的热力学极限。令 $z=s^1+\mathrm i s^2$，$G(x)=\langle z_0\bar z_x\rangle$，$D(x)=\Delta_{\rm lat}^2 G(x)$。使用 $G(x)\lesssim(1+|x|)^{-1}$ 及[格点 Laplace 的反射能量](../summable/laplacian.md#离开原点的界)。此处不要求磁 Wick 极限或二荷纪录。

## 两端各有正间隙

给 $0<c<1<C$。设 $R\le S$ 充分大，$U=\Delta_{\rm lat}\phi$，$V=\Delta_{\rm lat}\psi$，其中
$$
 \begin{array}{ll}
    \operatorname{supp}\phi\subset\{x:x_1\ge cR,\ |x|\le CR\},&
       \|\phi\|_\infty+R^2\|U\|_\infty\le C,\\
    \operatorname{supp}\psi\subset\{x:x_1\le-cS,\ |x|\le CS\},&
       \|\psi\|_\infty+S^2\|V\|_\infty\le C .
 \end{array}
$$
令 $p$ 为任意非负格点概率窗，支在 $\{|x|\le cR/32\}$，**允许单点**。对 $L$ 充分大，取
$$
          e_L=L^{-1}+\sqrt{L^5 D(\lfloor cL/8\rfloor e_1)} .
$$
它有界，在二进半径上平方可和。则任一整数 $n\ge1$ 有
$$
    \boxed{\quad
    |\langle z_p^2\bar z_U\bar z_V\rangle|
       \lesssim \sqrt{S/R}\ e_R^{\,1-1/n}e_S\log(2+n).
    \quad}                                                          \tag{1}
$$
隐常数与 $n$ 无关，不含 $p$ 的最小尺度。以 $n=\lceil\log(2+1/e_R)\rceil$ 取值可将 $e_R^{\,1-1/n}\log(2+n)$ 换成
$$
                   e_R\,\ell(e_R),\qquad
           \ell(x)=1+\log\log(e+1/x).
$$
$\ell$ 中的 $e$ 为自然对数底。相同的结论适用于第一轴换向，或把 $z_p^2$ 换成 $z_p z_{p'}$，$p'$ 是同样的任意概率窗。

## 一个带间隙的插入算子

取两张整格时间面在 $x_1=\pm l$，$l=\lfloor cR/4\rfloor$。在任一整面自旋边缘的复二阶空间中，用平移识别各面。定义算子 $A$，把右面函数 $F$ 乘位于两面之间的 $z_p^2$，给定左面取条件平均。$A$ 是收缩，因为 $|z_p|\le1$。$A^*$ 是反射并共轭插入后的同样算子。两侧投影为
$$
  u=\mathbb E[\bar z_U\mid x_1=l\text{ 的自旋}],\qquad
  v=\mathbb E[z_V\mid x_1=-l\text{ 的自旋}].
$$
由[整层 Markov 性](../../ising-ii/plane.md)，所求三点量是 $\langle v,A u\rangle$，内积第一项共轭。由反射和格点分部积分，
$$
                    \|u\|\lesssim\sqrt R\,e_R,\qquad
                    \|v\|\lesssim\sqrt S\,e_S .
$$
例如 $\|u\|^2$ 用右端真实反射等于在 $\phi$ 与其镜像窗之间插 $D$ 的二点，支撑沿第一坐标的距离至少 $cR$。由该方向的转移谱，$|D(t,y)|\le D(t,0)$ 且 $D(t,0)$ 在 $t\ge3$ 不增。两窗各自总绝对权 $O(R^3)$，即得右端界。左端同理，因 $l\le cS/4$。

对正算子 $A^*A$ 用谱测度和 Hölder，
$$
        \|A u\|\le \|u\|^{1-1/n}
                     \langle u,(A^*A)^n u\rangle^{1/(2n)} .          \tag{2}
$$
把右端高次项按整面 Markov 性复原。中间有 $2n$ 个宽 $2l$ 的相邻平移带，每带中央各放一个平移或镜像后的 $z_p^2$ 或 $\bar z_p^2$，两种荷交替。两外端各放一枚相反荷的 $U$，分别在两侧各自的半空间。每带的两枚同号腿在支撑中可以任意接近，但不能彼此配对。把这些平移带和两份端窗分别视作按次序编号的组，任意两组 $a,b$ 间的位置距离至少为 $c' R |a-b|$，$c'>0$ 只依赖 $c$。

## 每条腿的对数费用

给上述 $2n+1$ 枚正腿和同样多的负腿固定位置 $x_i,y_j$。由[同号导数比较](row.md#有限图)，有
$$
    0\le
    \left\langle\prod_i z_{x_i}\prod_j\bar z_{y_j}\right\rangle
       \le\left\langle\prod_i z_{x_i}\ e^{\sum_j\bar z_{y_j}}\right\rangle
       \le\prod_i\sum_j G(x_i-y_j).
$$
第一项比较在指数中取每个负腿编号一次，其余项非负。末步在固定反号源时依次取正号偏导，每个比值都不超过零正号背景的同一比值。已作偏导的稳定多项式仍稳定，零分母可从正源逼近。这里没有在高次时再付一项阶乘。

每组至多有两个位置，由距离下界可将每一行和上控为 $C_1\log(2+n)/R$。全部内窗的总权都是一，两份外端各付 $\|U\|_1\lesssim R$。故
$$
       \langle u,(A^*A)^n u\rangle
             \le C_2 R^2
                \left(\frac{C_1\log(2+n)}R\right)^{2n+1}.
$$
代入 (2)，$\log(2+n)^{1/(2n)}$ 有界，得到
$\|A u\|\lesssim R^{-1/2} e_R^{1-1/n}\log(2+n)$。再乘左端范数即为 (1)。

## 两个反向锥势的相邻增量

取实光滑函数 $\chi$，在 $(-\infty,a]$ 为零，在 $[b,\infty)$ 为一，$0<a<b<\infty$。写 $x=(x_1,x')$，
$$
     \xi_R^\pm(x)=
         \chi\!\left(\frac{\pm x_1-R}{\sqrt{R^2+|x'|^2}}\right),
       \qquad
     U_R^\pm=\Delta_{\rm lat}(\xi_{2R}^\pm-\xi_R^\pm).
$$
只把差作为一个整体使用。存在固定 $c_0>0$，对任何充分大的二进 $R$，可在所有支于 $\{|x|\le c_0R\}$ 的概率窗中取上确界，得到
$$
     \boxed{\quad
      \sup_p |\langle z_p^2\bar z_{U_R^+}\bar z_{U_R^-}\rangle|
                         \lesssim E_R^2\,\ell(E_R),\qquad
          E_R=\sum_{a'\ge0}2^{-a'/2} e_{2^{a'}R}.
     \quad}                                                         \tag{3}
$$
这里 $e_L$ 中的常数 $c$ 只依赖 $\chi$。$E_R$ 仍在二进半径平方可和。因为 $E_R\ge1/R$，又有
$$
     \sum_{j\text{ 充分大}}\frac1{\log(2+j)}
      \sup_p |\langle z_p^2\bar z_{U_{2^j}^+}\bar z_{U_{2^j}^-}\rangle|
         <\infty .
$$

为证，在每个锥上将势差按 $D=2^{a'}R$ 作光滑分割，$a'\ge0$，可取关于 $|x|/R$ 的二进分割。每块支在 $|x|\asymp D$、$\pm x_1\ge cD$。到二阶的任意 $\nu$ 阶连续导数至多 $C_\nu R D^{-1-\nu}$。确实当 $D\gg R$，过渡区中 $|x'|\asymp D$，将参数从 $R$ 积到 $2R$ 时一次参数导数多付 $1/D$。$D=O(R)$ 直接缩放。各块先分割再施格点 Laplace，所得 $\ell^1$ 范数至多 $C R$，磁二阶范数至多 $C R/\sqrt D$，由红外点值界求和。因此 $z_{U_R^\pm}$ 可按这些分量在磁二阶范数求和，不需单份 $z_{\Delta_{\rm lat}\xi_R^\pm}$ 有界。

在 $D\le D'$ 的一对块上，(1) 的右端多乘 $(R/D)(R/D')$，于是至多
$$
       C\, (R/D)^{1/2}(R/D')^{1/2}
                  e_D^{\,1-1/n} e_{D'}\,\log(2+n).
$$
另一种次序同样。用同一个 $n=\lceil\log(2+1/E_R)\rceil$，按可和权 $2^{-a'/2}$ 用 Hölder，得到 (3)。

## 所限几何

(3) 控制异侧锥，尚不能由此推出同侧径向测试也享有相同上界。连续空间有一个简单的区别。设 $G_0(x)=1/(4\pi|x|)$，$\mu$ 为紧支正测度，写
$$
          B(x,y)=\int G_0(x-z)G_0(y-z)\,d\mu(z).
$$
则 $B$ 是半正定分布，对光滑紧支 $\phi,\psi$ 有
$$
              B(\Delta\phi,\Delta\psi)=\int\phi\psi\,d\mu .
$$
因此一切异侧测试都给零。若 $\mu$ 在一个大环带中取 $|z|^{-3}dz$，同一径向壳上两份相同势可给逐档正的固定量。这个例子只区分两种测试，未要求其来自球面模型。
