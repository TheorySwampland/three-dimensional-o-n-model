# 真首达点的整球和全程时间

**研究推导，待复核。** 取[前方近场](../continuation/first.md#结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点及该处的周期极限。假设 W，取宽二荷纪录的共同子列，先热力学后格距。此处可以把前方半球扩大到**整球**，既计入已经走过的前缀，也计入日后折返旧侧的时间。甚至指定球心时只要未越过该面即可。

## 结论

从开负侧的非负光滑紧支磁窗 $w$ 出发，$J\in[0,1]$ 是[在闭负侧停下的入步报告](shift.md#结论)上的权，失败时为零。允许到达真面 $x_1=0$，在报告前不进入开正侧。在该报告上任选面上固定紧集 $K$ 中的点 $y$。特别可在首次触面时就取到达点。两道周期分面同时守住。记
$$
 M_J(k)=\int J\,d\mu_{w,k}
       =\int J V_q(i,k)\,d\nu,
 \qquad B_r=B_r(y),\qquad L(B_r)=\int_0^\tau\mathbf1_{B_r}(I_s)\,ds .
$$
右侧按实际活动点 $i$ 及其余表 $q$ 接终窗，$d\nu$ 是裸前缀。$k$ 可按 $y$ 选取，按磁窗单位读取。时间除以 $m_R=R^3b_R$，位置除以 $R$，$\tau$ 为全程时长。用 $\alpha\widehat G(\xi)=1/\psi(|\xi|^2)$，$\Phi(r)=1/\psi(r^{-2})$ 和 $q_0(r)=r/\sqrt{\Phi(r)}$。则对任意固定非负光滑紧支终窗 $h$、$0<r\le1$ 及整数 $k\ge1$，
$$
 \boxed{\begin{aligned}
 \limsup_R M_J(\mathbf1_{B_r})/\Phi(r)&\le C q_0(r),\\
 \limsup_R\int J\big(L(B_r)/\Phi(r)\big)^k\,d\mu_{w,h}
                  &\le C^{k+1} k!\, q_0(r).
 \end{aligned}}                                                     \tag{1}
$$
两项对停法和报告一致。$h$ 也可在旧侧。上式的 $k$ 先于格距固定。

## 不要求活动点在球心

令 $F(r)$ 是第一式分子上极限，取所有允许的停法、权和球心选择的上确界，也可以在取极限以前取上确界。写 $a=\Phi(r)$。有
$$
 \int_{|z|\le r}G(z)\,dz\le C a,\qquad
 G(r)\le C a/r^3,\qquad
 1\le\Phi(D)/a\le(D/r)^2\quad(D\ge r).
$$
前两式逐个 Yukawa 核积分再用径向单调，后一式由 Stieltjes 形式。取大二进常数 $B\ge32$，令 $d=Br$，先设 $d<b_0/8$，$b_0$ 取自[单侧杀死率 (3)–(4)](../continuation/first.md#依赖距离的单侧杀死率)，可令 $b_0$ 足够小。按面上边长 $r$ 的网格分片，$c$ 是片中心，$J_c=J\mathbf1_{\{|y-c|\le r,\ y\text{ 在该片}\}}$，边界不重复取。以 $0\le\chi_c\le1$ 光滑盖住 $B_{2r}(c)$，支在 $B_{4r}(c)$。取[该页 (11)](../continuation/first.md#在真首达点处使用)的光滑势 $v_c$，满足
$$
 0\le v_c(z)\le
 \frac{C\mathbf1_{\{z_1>d/2,\ |z-c|<4b_0\}}}
      {\Phi(d)^{1/4}\Phi(|z-c|)^{3/4}},\qquad
 \sup_{B_{4r}(c)}G_{v_c}w\le C\sqrt{\Phi(d)}.                        \tag{2}
$$
用 $1\le e^{-L(v_c)}+L(v_c)$ 分解 $M_{J_c}(\chi_c)$。

指数项放开筛选，以[普通桥的零场公式 (1)](../saturation/zero.md#宽纪录)得上界 $\langle G_{v_c}w,\chi_c\rangle+o(1)$。总和上极限至多 $C r\sqrt{\Phi(d)}$，因至多 $C_K r^{-2}$ 片。

线性项保留筛选。因 $v_c$ 仅在未动开侧，按[切开后的换端 (1)](shift.md#结论)为
$$
          \alpha M_{J_c}(v_c G\chi_c)+o(1).
$$
此处 $\chi_c$ 横跨两侧。固定 $r$ 时片数有限。按 $D=d/2,d,2d,\ldots$ 分环，$D\le |z-c|<2D$ 时有
$$
     (v_c G\chi_c)(z)\le
          C (r/D)^3 \left(\frac{\Phi(D)}{\Phi(d)}\right)^{1/4}
                       \mathbf1_{B_{4D}(y)}(z).
$$
在右侧还原同一份 $J$，故不乘片数。于是
$$
 F(r)\le C r\sqrt{\Phi(d)}
    + C\sum_{d/2\le D<4b_0}
           (r/D)^3\left(\frac{\Phi(D)}{\Phi(d)}\right)^{1/4}F(4D).
                                                                    \tag{3}
$$
将两边除以 $r\sqrt a$。右侧 $F(4D)/(4D\sqrt{\Phi(4D)})$ 各系数之和至多
$$
         C\sum_{D\ge d/2}(r/D)^2 (D/r) (D/d)^{1/2}
                         \le C/B .
$$
令 $B$ 足够大，系数和小于 $1/2$。大半径时放开筛选，用固定大终窗。对较小半径按 (3) 下降归纳即得 $F(r)\le C r\sqrt a$。

## 全程任意阶

按片先把 $L(B_r)^k$ 放大成 $L(\chi_c)^k$。将这 $k$ 枚标记排序，最早一枚在 $t$。用
$$
              1\le e^{-L_{0,t}(v_c)}+L_{0,t}(v_c).
$$
指数项放开筛选。由[两段公式 (2)](../saturation/zero.md#宽纪录)对后段取 $k-1$ 阶矩，含排序的 $k!$ 后极限为
$$
           k!\,\alpha^k \langle G_{v_c}w,\chi_c(G\chi_c)^{k-1}p_h\rangle ,
              \qquad p_h=Gh ,
$$
此处 $\chi_c$ 作乘子。用 $\|G\chi_c\|_{\infty\to\infty}\le C a$ 和 (2)，每片至多 $C^{k+1}k! r^3\sqrt{\Phi(d)}\,a^{k-1}$。

线性项仍保留筛选。将 $v_c$ 时间标记记成 $s<t$。它一定在报告以后。因而其后的 $k$ 枚标记不论在何侧，均可按[两段换端 (1)](shift.md#结论)的后段 $k$ 阶矩改为
$$
         k!\,\alpha^{k+1} M_{J_c}\big(v_c (G\chi_c)^k p_h\big)+o(1).
$$
这里先把 $s$ 以后的 $k$ 枚时间积分合成 $L_{s,\tau}(\chi_c)^k$。内核逐点至多为
$\|p_h\|_\infty (C a)^{k-1} v_c G\chi_c$。按 (3) 的同一分环及已证的 $F$ 上界，求和后至多 $C^{k+1}k! a^{k-1} r\sqrt a$。指数项求和也在此界内。大半径直接用固定大窗的普通桥矩式。得到 (1)。

特别当 Yukawa 谱总质量无限时，先取格距极限再送 $r\downarrow0$，真实首达点附近**两侧合计**的全程时间除以 $\Phi(r)$ 在每个固定正整数阶矩均消失。因此若希望用近场下界逼出有限谱总质量，可以在整球上找时间，允许此前的接近和此后的折返。这里没有给出这种下界，也不能把 (1) 直接用于随格距缩小的半径。
