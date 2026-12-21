# 保留外腿的稀疏集时长估计

**研究推导，待复核。** 用[远端相对矩](far.md)的有限图和 $D,w,F,h$。下文允许以下两套尺度。

* 不假设 W，取 $B(l)=\max_{i\le l}(i/l)^{7/4}b_i$。
* W 且无纯接触子列时，取 $B(l)=b_l$。此时固定一个 $3/2<\rho<3$ 使 $B(l)\lesssim (r/l)^\rho B(r)$ 对 $1\le l\le r$ 成立，见[格点输入](../clock/dipole.md#格点输入)。第一种情形记 $\rho=7/4$。

两者均取 $m(l)=l^3 B(l)$。对 $D$ 的非空子集 $A$，记
$$
       l=\lceil |A|^{1/3}\rceil,\qquad A^*=D\cap(A+Q_{16l}).
$$
则任意固定实数 $p\ge1$ 有
$$
 \boxed{\begin{aligned}
       \sum_{t\in D}\int T_A^p\,d\mu^J_{wt}
           &\lesssim_p \frac{X_r}{X_l}\,h(A^*)\,m(l)^p,\\
       \int T_A^p\,d\mu^J_{wt}
           &\lesssim_p \frac{a_s}{X_l}\,h(A^*)\,m(l)^p
                  &&(\operatorname{dist}(t,D)\ge s\ge4r).
 \end{aligned}}                                                       \tag{1}
$$
常数与 $A$ 的形状无关。第一行若用实际总质量 $h(D)$ 归一并在更高阶取根，则对任意固定 $p\ge1,\epsilon>0$ 有
$$
         \left\|\frac{T_A}{m(r)}\right\|_{L^p(\sum_{t\in D}\mu^J_{wt}/h(D))}
        \lesssim_{p,\epsilon}
                  (|A|/|D|)^{(3-\rho)/3-\epsilon}.
$$
这里用 $X_r/X_l\lesssim(r/l)^2$。可在进入大盒前选 $A$，只需其后 $D$ 保持所需局部二点下界且在先前还未读过。这里没有允许根据读完这条桥之后的资料选择子集。

## 小窗及一枚自由负端

先记下一项微调。对两套尺度，[远目标 (1)](far.md)的 $a_s$ 都可换成 $g_{\lfloor s/4\rfloor}$。第二种尺度用 $a_s\asymp g_s$。第一种尺度在所引证明中只有两处使用远端。普通配对至多 $g_s$，最后的 $H^J_{ty}(x)$ 对 $x,y$ 在小胞内、$t$ 在远处时至多
$$
          C g_{\lfloor s/4\rfloor} B(1\vee|x-y|),
$$
由[短移 (1)](../../large-charge/shortshift.md#一个缩小的反射窗口)及有零腿时的直接配对。分格时远端尺度固定，故此上界始终有效。

于是对于边长 $l$ 的任一子胞 $E\subset D$，
$$
    \sum_{t\in D}\int T_E^p\,d\mu^J_{wt}
                 \lesssim_p \frac{X_r}{X_l} h(E^*) m(l)^p,
                \qquad E^*=D\cap(E+Q_{10l}).                         \tag{2}
$$
对距 $E$ 不到 $4l$ 的终点，在 $D$ 中取边长至多 $9l$ 的格胞包住 $E$ 及这些终点，取法使格胞包含于 $E^*$，用近端相对矩。若 $r<9l$ 而某一方向须加长，仍可各轴分别把所需区间扩充到最长区间的长度。对更远的终点用刚才的改进，再用
$\sum_{n\le r} n^2 g_{\lfloor n/4\rfloor}\lesssim X_r$，这是[位置比较 (3)](../../infrared/scale.md)及固定倍率比较的结果。下文只需 (2) 在边长为 $l$ 和常数倍 $l$ 时的版本。

对任意 $x,y_0\in D$，令
$$
       M_x=\sum_{z\in D\cap(x+Q_{\lfloor l/4\rfloor})} H^J_{wz}(x)
                                                +m(l)h_x .
$$
有
$$
 \sum_{y\in D\cap(y_0+Q_{\lfloor l/32\rfloor})}H^J_{wy}(x)
              \lesssim M_x,\qquad
                \sum_{x\in A} M_x\lesssim h(A^*)m(l).              \tag{3}
$$
第一式用三角
$H_{wy}(x)F_{xz}\le H_{wz}(x)F_{xy}+h_x H_{yz}(x)$
对 $z$ 在定义中的小盒求和，分母至少 $c X_l$。任意所取 $y$ 窗有 $\sum_y F_{xy}\lesssim X_l$。另有 $\sum_{y,z}H_{yz}(x)\lesssim X_l m(l)$，当 $|y_0-x|\le 2l$ 时由[单个二荷的求和](far.md#远端的交换)得到。其余情形近腿为 $z$，远腿用 $a_{|y-x|}\lesssim a_l$，同样成立。第二式只须将 $A$ 划到边长 $l$ 的胞内，胞向外加厚 $l/4$ 后用近端一次矩，再用有界重叠求和。所有覆盖可在 $D$ 内完成，末段不满时把同样长度的末胞贴到边界，重叠仍有界。

## 分离标记从弱外端交换

取固定奇数 $j\ge1$。对 $x_1,\dots,x_j\in A$ 互距及其到 $t$ 的距离均至少为 $l$ 的部分求和，记作星号。写
$$
 P=2\sum_i\sigma_i x_i-w-t,\quad
      \sum_i\sigma_i=1,\quad I=\{i:\sigma_i=1\},\quad k=|I|.
$$
记 $\mathcal L$ 表示对 $t\in D$ 求和或者固定一个远目标 $t$，相应取 $W_*=X_r$ 或 $W_*=a_s$。将证明
$$
          \mathcal L\sum_{x_1,\ldots,x_j}^{*} C_J(P)
               \lesssim_j \frac{W_*}{X_l} h(A^*)m(l)^j .            \tag{4}
$$
$l$ 有界时将二荷拆开，直接抽出 $w,t$ 的普通配对，$|A|$ 有界，已得 (4)。

在第一种尺度，按[局部偶极下界 (3)](far.md#远端的交换)取各 $y_i\in D\cap (x_i+Q_{\lfloor l/32\rfloor})$，排除中心。第二种尺度只取其中 $|y_i-x_i|\ge l/64$ 的点，因固定倍数比较，该下界仍成立。令 $Q=\sum_{i\in I}(x_i-y_i)$。这次从 $w$ 开始交换，得
$$
        X_l^k C_J(P)\lesssim_j
          \sum_{(y_i)}\sum_{i\in I}\sum_{\xi\in\{x_i,y_i\}}
              C_J(P+w-\xi)\, C_J(Q-w+\xi).                         \tag{5}
$$
第一表恢复全格，第二表保留 $J$。对第一表有
$$
 \begin{aligned}
      \mathcal L C_J(P+w-x_i)&\lesssim_j W_* B(l)^{j-1},\\
      \mathcal L C_J(P+w-y_i)&\lesssim_j
                          W_* B(l)^{j-1} B(|x_i-y_i|).
 \end{aligned}                                                       \tag{6}
$$
$\mathcal L$ 中仍限制 $t$ 到各 $x_h$ 至少为 $l$。

* 第一种尺度，用[在最长边断开欧拉路 (4)](../../large-charge/finitebridge.md#在最长边断开欧拉路)。第一行余下二荷各付 $C B(l)$，第二行除 $x_i$ 外也各付这一项，$x_i$ 付 $C B(|x_i-y_i|)$。只有一枚普通端 $x_i$ 或 $y_i$ 与 $t$ 配出一个 $g_{\lfloor |t-\xi|/(Cj)\rfloor}$。若 $j=1$ 且第一表已无二荷，用普通二点即可。对 $t$ 求和至多 $C_j X_r$，固定远目标时至多 $C_j a_s$。
* 第二种尺度，$\xi$ 和其余位置都已分离。用[分离估计 (4)](power.md#一个分离上界)及其中指定远端的版本，令 $D_t=\min_h |t-x_h|$，得 $C_j g_{D_t}$ 乘相应的二荷因子。对 $t$ 求和时按最近的 $x_h$ 分开即可。

到 $y_i$ 时，第二表不含 $y_i$，其它 $y$ 求和后由普通配对至多为 $C_j X_l^{k-1}\sum_{h\in I}h_{x_h}$。第一表的 $B(|x_i-y_i|)$ 求和至多 $C m(l)$。到 $x_i$ 时，第二表有一枚 $2x_i$，对全部 $y$ 求和后至多
$$
                C_j X_l^{k-1}
                       \left[M_{x_i}+m(l)\sum_{h\in I}h_{x_h}\right].
$$
确实抽去所有普通正端，若 $w$ 保留到最后，与剩下一枚 $y$ 的三点求和用 (3)。若 $w$ 已配给 $x_h$，最后两枚 $y$ 所在的两个窗可以相距很远。对其三点仍有 $C X_l m(l)$ 上界。两窗都在 $x_i+Q_{4l}$ 内时用[单二荷求和](far.md#远端的交换)，其余情形远腿总在至少 $2l$ 外，给 $C a_l$，近腿的 $B$ 权在任一小窗的和至多 $C m(l)$，故得所需上界。

由此对一枚保留的位置用 (3)，其余 $j-1$ 枚各付 $|A|\le l^3$。代入 (5) 后正得 (4)。

## 有一个小胞时间占优时

逐步列按 $A$ 中的实际时间成比例抽 $j$ 个点。互距及到 $t$ 均至少 $l$ 的概率若有一半，$T_A^j$ 由两倍分离时间标记支付，直接用 (4) 及[奇数次时间展开](../../embedding/association/harmonic-bridge.md#保留两根普通腿)。否则有一个边长 $l$ 的胞承载至少 $c_j T_A$，因为每个半径 $l$ 的球只交有界多个格胞。把全部这样的可能格胞的 $T_E^j$ 求和，近目标用 (2)，远目标用[远端矩 (1)](far.md)。只取交到 $A$ 的胞，其 $E^*$ 都在 $A^*$ 内，重叠次数有界。于是得到 (1) 的奇数阶。在相邻奇数阶之间插值，完成证明。
