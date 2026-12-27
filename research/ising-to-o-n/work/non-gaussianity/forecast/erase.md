# 可变间隙上的同号配对与整盒四阶切片

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限。假设 W，沿 $3/2<\rho<2$ 宽二荷纪录。这里把[局部亏损下的实场定向](../frame/orient.md#结论)用到格距相关的小胞，同时保留[分离点插值](spaced.md#固定阶的插值)。这可以去掉[交错排列比较](crossed.md#三四分量)对同对四阶切片的分量数限制。

## 结论

用[宽纪录主窗](spaced.md#结论)的 $Y,K,v,n,\eta$。置
$$
       Z=(Y^1+\mathrm iY^2)/\sqrt2,\qquad
       \pi[Z_i\bar Z_j]=K_{ij},\qquad H_i(f)=(Kf)_i.
$$
至少在本页，$Z_f$ 按格点权求和，不再另除体积。取
$$
                 \alpha=17/12,\qquad \beta=3/2 .
$$
对任意固定 $p\ge1$，实际格点 $i_1,\ldots,i_p$ 在主窗盒中，彼此间距至少 $R\eta^\alpha$。则存在 $a>0$，对任意 $|f_i|\le C v_i$ 一致有
$$
   \boxed{\qquad
   n^{p/2}\left|\prod_{l=1}^p H_{i_l}(f)
      -\frac1{p!}\pi\Big[\prod_{l=1}^p Z_{i_l}\,(\bar Z_f)^p\Big]\right|
             \lesssim_p\eta^a .
      \qquad}                                                       \tag{1}
$$
$\bar Z_f$ 表 $\bar Z$ 按 $f$ 求和。可极化拆开各 $f$，此时第一项按所有配对取平均。特别对[正交四阶型](../summable/average.md#两对变量的正性)，相同上界的实窗 $f,h$ 可以带号，不要求正则性，
$$
 \boxed{\begin{aligned}
    \sum_{ij}|S(i,j;f,h)|^2 &\lesssim\eta^{4+a},\\
    \|\kappa(Y,Y,F^\top Y,J^\top Y)\|_{\rm HS}
                           &\lesssim\eta^{2+a/2}.
 \end{aligned}}                                                     \tag{2}
$$
第二行的 $F,J$ 允许任意逐点混色及复系数，逐点模至多 $C v_i$。指数可缩小。位置覆盖整个主窗盒，两个自由指标无间隙要求。

## 删去各点附近的源

先设 $c v\le f\le C v$，其余由正窗附近插值。取 $0<\delta<1/10$ 充分小，令 $w$ 为 $f$ 删去各个 $i_l$ 的半径 $R\eta^\delta$ 邻域以后的窗。由[普通增长](../twoplane/regular.md#结论)及 $n=R^3$，
$$
   H_x(f-w)\lesssim n^{-1/2}\eta^{\delta(3-\rho)},\qquad
                  H_x(w)\asymp n^{-1/2}
$$
在整个主窗盒上一致。确实一座小盒中的 $d^{-\rho}$ 积分至多为半径的 $3-\rho$ 次幂乘固定常数。$H_x(f)$ 本来由 $Kv=v$ 上下控制。

同号标签、共同反号窗的原始荷矩逐项非负且随反号窗单调，见[两荷源的系数](../../continuity/cone-source.md#平面荷的逼近系数)。[定向式 (2)](../frame/orient.md#结论)的左侧非负即给配对积上界。于是
$$
  0\le \prod_l H_{i_l}(f)-
          \frac1{p!}\pi\Big[\prod_l Z_{i_l}(\bar Z_f)^p\Big]
    \le \prod_l H_{i_l}(w)-
          \frac1{p!}\pi\Big[\prod_l Z_{i_l}(\bar Z_w)^p\Big]
                       +C_p n^{-p/2}\eta^{\delta(3-\rho)} .
                                                                    \tag{3}
$$
这样只需在已分离的 $w$ 上估计。删去操作在以下移动实际格点时保持不变。

## 一枚真点控制局部亏损

对距某一 $i_l$ 至多 $2R\eta^\beta$ 的任意格点 $x$，$w$ 和 $x$ 的间隙至少 $R\eta^\delta/2$。由[分离估计 (1)](spaced.md#结论)取一枚自由点及三根 $w$，损失取 $1/4$，有
$$
  0\le H_x(w)K(w,w)-\tfrac12\pi[Z_x Z_w\bar Z_w^2]
          = S(x,w;w,w)\lesssim n^{-1/2}\eta^{4-1/4}.
                                                                    \tag{4}
$$
这里 $\delta$ 按这份固定阶估计取小，与标记总数 $p$ 无关。盒界也可用单侧点值插值。

在每个 $i_l$ 旁取一座边长 $\lfloor R\eta^\beta\rfloor$ 的格胞，包含该点且在盒内，用 $b_l$ 表相应等权概率列。令 $V_l=K(b_l,b_l)$，$L_l=K(b_l,w)$。由核上界、(4) 及正底，
$$
       V_l\lesssim n^{-1}\eta^{-\beta\rho},\qquad L_l\asymp n^{-1/2},
   \qquad
       d_{b_l|w}=K(w,w)-\frac{\pi[Z_{b_l} Z_w\bar Z_w^2]}{2L_l}
                           \lesssim\eta^{4-1/4}.
$$
在[实场定向式 (2)](../frame/orient.md#结论)中取 $t=\eta^{-7/2}$，由于 $\beta\rho<3$，有
$$
              t d_{b_l|w}+\frac{\sqrt{V_l}}{\sqrt t\,L_l}
                                    \lesssim\eta^{1/4}.
$$
该有限图比较可在每个固定格距先取周期热力学极限再用。于是 (3) 右侧的 $w$ 亏损乘 $n^{p/2}$ 后，在这些格胞的乘积平均至多 $C_p\eta^{1/4}$。由于逐点非负，这也是绝对值的平均。

## 从小胞回到真点

在这些小胞中，$w$ 亏损的每一格坐标变动时均有固定次数多项式逼近，乘 $n^{p/2}$ 后误差至多 $C_p\eta$。这里说明[固定阶插值](spaced.md#固定阶的插值)在较小间隙上的使用。取 $d_*=R\eta^\alpha/2$，$H=\lfloor R\eta^\beta\rfloor$。该处证明只需

1. 其余自由点和不作差分的体窗与待动点至少隔开 $d_*$。
2. $R/d_*$ 是 $1/\eta$ 的固定幂次量级，$H/d_*$ 至少有固定正幂衰减。
3. $H$ 至少按 $R$ 的固定正幂增长，以便选取对数多个外推节点。

前两项显然，后一项由[主窗下界 (2)](spaced.md#体窗尺度)给 $H\gtrsim R^{1-\beta\rho/4}$。具体将该处外推后的界代入，取 $l=\lceil C_0\log(1/\eta)\rceil$ 个外推节点，原始矩中的误差至多
$$
               C_{p,m}\eta^{-C_p\alpha}
                     (2^{-l}+C_p^l\eta^{(\beta-\alpha)m}).
$$
先增大 $C_0$ 再增大固定插值阶 $m$ 即可。这里没有随重数增长的真点，所有插入都是普通磁腿。按[点值提取](spaced.md#提取点值)用各胞均匀概率的有界有号权读回 $i_l$ 处的值。故 $w$ 的逐点亏损乘 $n^{p/2}$ 后为 $O_p(\eta^{1/4})$。用 (3)，再在常数正窗的小邻域内作固定次数极化，即得 (1)。同理可把 $\alpha$ 换成任意固定 $0<\alpha<4/\rho$，此时选 $\alpha<\beta<4/\rho$，并在 (4) 和 $t$ 的选取中保留 $4-\beta\rho$ 的一部分余量。

## 二自由腿的平方和

$p=2$ 时 (1) 左端为 $n|S(i,j;f,f)|$。先取 $c v\le f\le C v$。在间隙至少 $R\eta^\alpha$ 的部分，由 $S(i,j;f,f)$ 逐项非负且 $S(v,v;f,f)\lesssim\eta^4$，有
$$
              \sum_{\rm 分离} |S(i,j;f,f)|^2
                    \lesssim \eta^a S(v,v;f,f)
                    \lesssim\eta^{4+a}.
$$
其余部分用 $n S(i,j;f,f)\lesssim1$ 和体积 $O(\eta^{3\alpha})$，因 $3\alpha>4$ 得 (2) 第一式，允许缩小 $a$。带号不同窗逐根极化。再用[交错排列 (1)](crossed.md#任意有限分量数)和[配对系数的恒等式](../summable/average.md#两对变量的正性)得第二式。

只求 (2) 时还有一份更短的[有限图行和排序](../frame/rowmass.md#有限图)证明。取 $f\asymp v$ 作正窗再极化即可，所需的各行 $L^q$ 条件由普通增长给出。上述插值另给 (1) 的逐个格点误差。
