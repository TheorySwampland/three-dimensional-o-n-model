# 把实际一步的局部插入换成无移除实核

**研究推导，待复核。** 用[中间步的历史](history.md)、[局部质量插入](insertion.md)及[无移除实核](kernel.md)。$i=h+1$，$a=a_h$，$\ell=\ell_i$。以下固定物理耦合。凡用指数 $cK\ell$ 吸收固定幂次，速率均取自先给定的小场类、实步 Hessian 类及递推局部类，按[原顺序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L87-L96)预先增大窗口常数 $K$，再选其余小量。常数前因子可依赖 $K$。所有估计对 $N\ge i$ 和充分大容许环面成立。

## 定义

给定增广正律上的第 $j$ 层实际配置 $Y_j=(z_j,U_j)$。取
$$
                 b_j=g_j^{2/5},\qquad
                 n_j=\lfloor K\ell_j/10^4\rfloor .
$$
先把 $g_j z_j$ 径向截于模长 $b_j$。以 $p$ 为中心作[径向规范和折叠](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L24-L79)，半径 $n_j$，键取主角并截于 $[-b_j,b_j]$。所得全表记为 $U_{j,p}^\flat$。相应的局部读数
$$
        C_j^\flat(p;f)=C_j(p,U_{j,p}^\flat;f),\qquad
        P_h^\flat(q;f)=P_h(q,U_{h,q}^\flat;f)
$$
均可测且规范不变，因径向规范只剩中心相位，折叠和截断均与其交换。$C_j^\flat$ 只用半径 $n_j+1$ 的实际配置，$P_h^\flat$ 也仅用这样的第 $h$ 层配置。$C_N^\flat(p;f)$ 正是裸质量读数作上述标量截断。记
$$
     R_h(q;f)=\sum_{x\in B(q)} C_i^\flat(x;f)-P_h^\flat(q;f).
$$
则对任意实测试表 $\|f\|_\infty\le1$，
$$
   \boxed{\quad
       \log\mathbb E_{\rm true}
                 \exp\left(a^{-1/10}\sum_q R_h(q;f)\right)
                                      \le C M^3 .
        \quad}                                                       \tag{1}
$$
各块测试可完全不同。$\mathbb E_{\rm true}$ 对实际的正增广律取值。

## 一个球内的条件密度

在[历史表示 (1)](history.md#保留一步读数)中保留本步和前一高度的实际读数。其对标量及连续两层的适用性与[末层标量](witness.md#正律上的径向读数)相同。先给整条历史乘这两个高度的有界联合函数，再逐步对实际配置作结构求和。两层均按相应角点相位变换，读数不变。换元后保留这两个高度，先对更细活动积分归一，随后按原条件律积分。这就把 (1) 左边的正期望写成末层有符号权与正条件期望的组合。

固定历史的分量、保留数据与至 $h$ 为止的配置。此步实际标签为移心后的 $\eta$，含虚设标签，$H_h=\mathrm{HO}(\sigma,h)$。称 $q$ 为内部站，若其下方的块到 $H_h$ 的距离大于 $30r_i$，$r_i=\mathrm{rh}(i)$。其余站数至多 $C|H_h^+|$，见[铺分扩大](history.md#保留区与有符号权重的总量)，将其中常数 $5$ 改为 $31$ 不影响体积比。内部站有[参考解](history.md#全部窗口内的小参考场)，以 $F$ 表示 $q$ 处的解，$\lambda$ 表示相应实规范。按[参考场和层数据界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L101-L121)，它的全局高度 $h$ 归一数据 $U^*$ 满足
$$
         \|U^*\|_\infty\le C(a_h+r_h\sqrt{g_h}\ell_h^8)
                                               =o(b_h).
$$
同一参考解满足[局部比较的输入](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDensProof.lean#L1509-L1529)。取块角点 $x_1$，$\mathcal B$ 为以 $x_1$ 为中心的 $i$ 层格球，半径 $L=\lfloor K\ell/100\rfloor$。每站所有标签一同取入。球上都是活动标签且移心为零。

固定球外的任意窗内标签。球内真实条件律与下述参考条件律的**归一对数密度差**至多 $C e^{-cK\ell}$。参考律是无移除步 $\mathbb P_{U^*}$ 的标量标签先按
$$
       \eta_x\longmapsto
             e^{-\mathrm i(\lambda(\operatorname{bl}x)
                                +\mathrm{phs}(F,x))}\eta_x
$$
代入，键标签不动，然后固定球外坐标。对参考侧，实际球外的移心窗可能与参考窗不同。因此在半径 $2L$ 以外的参考标签一律改成零，在 $L$ 与 $2L$ 之间用原值，最后按上述旋转代入。半径 $2L$ 内两窗相同，标量旋转保持圆盘。参见[标签旋转](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLawProof.lean#L844-L870)。

**密度差的证明。** 用 [NearHol 的构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDensProof.lean#L2288-L2354)与[实际逐站分解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L718-L747)，在单点参数系统、无开关下读[局部比较 Agr](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDensProof.lean#L1003-L1041)。其参数 $\mathrm{lm}>0$ 可预先选小。记
$R=K\ell+100\ell/\gamma$。对距 $x_1$ 小于 $R$ 的站 $z$，实际与参考的二次矩阵行差有
$$
    C e^{-\nu d(z,z')}\exp(-\gamma(R-d(z,x_1))/200)
$$
的界。两份余项的混合差分之差，对非空标签站集 $U'$ 有界
$$
  C |U'|\,\mathrm{lm}^{|U'|}
       e^{-(69\gamma/100)\mathrm{net}(z,U')}
                            \exp(-\gamma(R-d(z,x_1))/200).
$$
这里 $\mathrm{net}$ 为连接 $z,U'$ 的最短网络。后一界来自 Agr 的 a4 展开 $\mathrm{Eb}$，标签模不超过 $9K^2\ell^8/8$。两侧各自的界去掉最后一个指数，实际侧用[全站混合差分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L2441-L2445)，参考侧用 Agr 的 r2。用小的固定 $\mathrm{lm}$，这两项界按[网络计数](window.md#变动窗口的实参数代价)求和时可以各保留一半距离指数。

比较球内标签从零变为任意窗内值时的指数增量。只需二次式中至少一端在球内的项及 $U'$ 触球的混合差分。涉及 $2L$ 外标签的项各自用距离尾，因为两端或网络中有距离至少 $L$ 的两点。$z$ 在 $2L$ 外的余项同理。余下的项两边用相同标签，以行差和混合差分之差估计。对 $z,U'$ 求和至多付 $C\ell^C$ 乘这些指数小量。两窗在球内相同，故指数增量的统一误差在条件归一后至多加倍。这就给出所述密度差。尤其没有将整层体积乘一个仅按标签耦合小幂次的误差。

## 球心的读数

在上述条件下，
$$
 \begin{aligned}
 \left|P_h^\flat(q;f)-P_h(q,U^*;f)\right|&\le C e^{-cK\ell},\\
 \left|\sum_{x\in B(q)} C_i^\flat(x;f)
   -\sum_{x\in B(q)} C_i(x,D(U^*,\mathrm{Ro}\,\eta);f)\right|
                                       &\le C e^{-cK\ell}.           \tag{2}
 \end{aligned}
$$
第二式中外部标签可用上一节的置零版本。说明为何两边用的局部规范可相配。

若两张小实表在一枚球内由圆周规范变换相连，且各键角都充分小，则键角差的离散旋度是 $2\pi$ 整倍数，绝对值小于 $2\pi$，故为零。在该球逐边积分得到实规范，常数取成中心指定的相位。其格 Lipschitz 常数至多两份角上界之和。延拓到全环面可用 $\min_y(\lambda(y)+C d_1(x,y))$，$y$ 取球内点，$d_1$ 为图距离，因球远小于环面，两点间最短路可在球内走。规范变换后的全表仍在稍大的小球内。在所读站，变换后表格只在球外不同时，按[局部导数](insertion.md#定义与场界)和[核导数](kernel.md#单步修正)求尾就有 $Ce^{-c\text{半径}}$ 的误差。球内另有逐坐标小量时，加其大小乘固定常数。第 $h$ 层参考数据在半径 $r_h$ 内与实际配置规范相连，[实际参考界](history.md#全部窗口内的小参考场)使半径 $n_h$ 内无截断。径向键角至多 $2 n_h K^6 r_h g_h\ell_h^8=o(b_h)$。第一式得证。

对第二式，在 $B(q)$ 的 $2n_i+12$ 邻域，[实际中心与标签](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNearProof.lean#L1190-L1218)为 $\mathrm{zc}+\eta$ 与以 $\mathrm{tc}+g_i\eta$ 取纤维的键。把确定中心的每份折叠背景换成参考 $F$ 的数据。因[中心折叠](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L69-L100)以对应块为中心，半径 $\lfloor r_i/10\rfloor-6$，其球在参考球内。如上作规范提升，中心所读的第 $i$ 层标量数据与键数据由[小场局部性](insertion.md#定义与场界)相差至多 $Ce^{-cK\ell}$，这里用层单位。代入中心时，径向规范在块中心为一。按[相位与键平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L50-L71)，细层相位在实规范改变下增加子站规范减其块均值。故以实际轴规范表示的参考中心标量要乘 $e^{\mathrm i(\lambda(\operatorname{bl}x)+\mathrm{phs}(F,x))}$，加实际标签后恰等于旋转后位移再乘这一相位。相应轴规范键角为参考子层角加相位的起点值减终点值。块内树键为零，跨面所有键的共同相位在取相对参考键时抵消。

在这种规范下，参考子层键平均就是实际粗键。确实树相位减过块均值，故其块均值零，沿五步直线的平均只留下粗规范端点差。所用角均在小邻域，环路对数无跨支。标签位移对树键及平均均为零，其在自由键的相对值正是 $g_i\eta$，见[提升坐标](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L71-L99)。由[纤维公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L113-L128)，这些相对值和平均决定全键。在计算平均时只取固定长度环路的主对数，故上述中心误差仅乘固定常数。两份 $i$ 层数据于是局部规范相连到 $Ce^{-cK\ell}$ 的误差。实际配置在球内满足参考界，故标量和径向键角都不被截断。再次用局部导数即得第二式。若直接以完整标签代入参考积分而不在外部置零，所差也仅为指数尾。

## 条件涨落与逐色求和

用 (2)、条件密度差和[固定外部标签的均值界](kernel.md#统一凸性与局部协方差)，有
$$
     \left|\mathbb E_{\rm step}
           (R_h(q;f)\mid\eta_{\mathcal B^c})\right|
                                          \le C e^{-cK\ell}.
$$
这里参考积分从给定外部条件还原为全积分，球心的 $125$ 个子站与外部的距离至少 $L-4$。在改变球内标签时，参考读数的振幅至多
$$
                  C a\,g_i b_i\,\ell_i^C\le C a^{17/10}\ell_i^C .
$$
因为[一阶导数界 (3)](insertion.md#定义与场界)含背景大小，参考位移数据至多 $C b_i$，实际标签步长为 $g_i$。由 (2) 此振幅界也适用于真实读数。实变量若振幅不超过 $A$，中心化后对数母函数至多 $s^2 A^2/2$，对两次导数用倾斜律的同一方差界即可。于是球外任意条件下
$$
       \log\mathbb E_{\rm step}
          (e^{s R_h(q;f)}\mid\eta_{\mathcal B^c})
               \le C|s|e^{-cK\ell}+Cs^2 a^{17/5}\ell_i^C.            \tag{3}
$$

将所有内部站着色，使同色球互不交，颜色数 $m\le C\ell_i^3$。每个实际读数仅读本球内标签，因为折叠半径是 $n_i$，纤维只额外读九步，粗场已固定。故同色乘积可以依次按球用 (3)，无须实际的条件独立。各色用 Hölder，取 $s=m a^{-1/10}$，总指数至多
$$
 C M^3 a^{-3}
       \left(a^{-1/10}e^{-cK\ell}
                           +m a^{-1/5}a^{17/5}\ell_i^C\right)
                   \le C M^3 .
$$
非内部站用 $|R_h|\le C a$ 的平凡界，所付 $C a^{9/10}|H_h^+|$ 可由[保留区成本 (2)](history.md#所需结论)支付。先对给定历史用以上条件界，再对末层有符号权取绝对值，正好只多 $e^{C M^3}$，由此得 (1)。
