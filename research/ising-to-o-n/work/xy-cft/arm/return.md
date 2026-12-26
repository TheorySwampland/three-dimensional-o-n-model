# 二荷增长纪录处任意合格小半径的内部迟返

**研究推导，待复核。** 三维零场自由 XY，在 $\beta_\chi$。用[指定三点](pivot.md)的普通桥 $\mu_{ab}$、轴向二荷平方根 $b_l$、普通盒单位 $g_l$ 和 $\Gamma_l=l^3 b_l$。这里只需一个外半径 $R$ 满足
$$
           b_l/b_R\le C_0(R/l)^p\qquad(1\le l\le R),
                        \qquad 1<p<3/2 .                          \tag{1}
$$
[二荷增长纪录](../winding/record.md#同一列的两个性质)使 (1) 成立。由[原格二荷和下界](../endpoint/power.md)可取正下密度的一列。另取 $s$ 为[二荷合格](margin.md#合格性所给的局部估计)的小半径，即某个固定 $\rho\in(5/2,3)$ 下
$$
     B(l)=\max_{1\le j\le l}(j/l)^\rho b_j,\qquad B(s)\le C_1 b_s.
$$
把 $\rho$ 取得更接近三不影响此假设，以下可取 $\rho> 4-(3-p)=1+p$。

## 两个时间方向

设 $a,b$ 各距格胞 $U$ 在 $[cR,CR]$，$U$ 直径至多 $CR$。取时刻 $v$ 所在点为 $x_v$，写
$$
        \mathscr M(F)=\frac1{g_R\Gamma_R}
                \int\!\!\int_{x_v\in U}F\,dv\,d\mu_{ab}.
$$
下文先取 $|a-b|\ge cR$。也可将端点按两份非负概率窗独立平均，只需上面的支撑距离且两窗每个点权至多 $C R^{-3}$。全体端标签均可在读桥以前给定。

给定 $1/R\le h\le c/100$，在时刻 $v$ 前后分别走至首次距 $x_v$ 至少 $\lceil hR\rceil$，从该到达起的其余时间表合计为 $T^{\rm out}_{v,h}$。有某些 $C',P,\eta>0$，使对任意满足上述合格条件、$1\le s\le hR/100$ 的半径均有
$$
   \boxed{\qquad
      \mathscr M\left[\frac{T^{\rm out}_{v,h}(x_v+Q_s)}{\Gamma_s}\right]
                               \le C' h^{-P}(s/R)^\eta .
   \qquad}                                                         \tag{2}
$$
允许将 $s$ 厚化固定倍，保持 $s\ll hR$。在[两档分离的迟返](../endpoint/pairing.md)中要预选第二个合格半径。本页改用实际比值 $b_s/b_R$ 选取分隔距离，由 (1) 支付所有更短尺度。

由[普通与二荷的历史转换 (2)](../winding/record.md#两方向的纪录传递)及滑动红外，
$$
           R/l\lesssim g_l/g_R\lesssim (R/l)^p,
                     \qquad B(l)\lesssim (R/l)^p b_R .
$$
令 $\delta=s/R$，$D=b_s/b_R$。由[单向历史比](margin.md#合格性所给的局部估计)，
$$
                  c'\delta^{-1}\le D\le C_0\delta^{-p}.
$$

## 以实际二荷比取管宽

只处理向 $b$ 的一侧，$T^+$ 为此向的停后时间，$\mathcal P$ 是含该标记的已读前段至停点。取小 $\lambda>0$ 满足
$$
                   (1+\lambda)(p-1)<1/2,\qquad
                         r_*=R D^{-1-\lambda}.
$$
$r_*$ 有界时在下节直接估计全部。以下设其大于充分大的固定常数，取 $r=\lfloor r_*\rfloor$，只须处理 $\delta$ 充分小。$r/s\lesssim D^{-\lambda}$。按距 $\mathcal P$ 的距离，在 $x_v+Q_s$ 内的 $C_2 r$ 近区用距离 $dR$ 的二进层 $E_d$，末层取固定格宽。

沿用[真实标记与停后稀疏集 (3)–(4)](../axis/inner.md#以真实标记积分代替定长时钟)的推导，作如下替换。外与内的包络指数都取 $\rho$，两处分格单位分别为 $\Gamma_R$ 和 $\Gamma_s$，因为 $B(R)=b_R$ 及 $B(s)\lesssim b_s$。对每份原端点表按确定位置作停后换端。分离多标记中的两个普通腿若互距 $\asymp R$，在[局部荷表 (3)](../axis/cell.md)中按 $C g_R$ 支付，故无需对端窗求和。若用稠密端窗则保留该处原来的行和估计。小盒命中也可对两枚确定远腿直接用[命中界 (1)](../../non-gaussianity/transport/box.md)，再除 $g_R$。对停点只要求仍在给定格胞的 $cR/10$ 邻域。这些常数均与 $h$ 无关。

据此，在任意固定的 $\gamma<1$ 下，
$$
            \mathscr M(|E_d|/s^3)
                 \lesssim\frac{R^3\Gamma_s}{s^3\Gamma_R}
                                  d^\gamma =D d^\gamma=:\nu_d .
$$
这一步是对每个候选 $y$ 以全程 $T(y+Q_s)$ 上界可选的标记时间，再用足够高固定矩与命中质量做 Hölder。取 $\gamma$ 使 $\gamma>1/(1+\lambda)$，则
$$
             \nu_d\lesssim d^{\gamma-1/(1+\lambda)},\qquad
                               d/\delta\le\nu_d^{1/2}
$$
在 $\delta$ 充分小时成立。第二项由 $1/\delta\lesssim D$ 和 $d\lesssim D^{-1-\lambda}$ 即得。按 $|E_d|/s^3\le\nu_d^{1/2}$ 与否用停后稀疏集及全程上界，正如[近区分层](../endpoint/pairing.md#距已读位置近的部分)，有
$$
     \mathscr M(T^+(E_d)/\Gamma_s)
          \lesssim_m d^{-C_3/m}\nu_d^{\theta/2}
                             +\delta^{-\rho/m}\nu_d^{1/4}
$$
对 $0<\theta<1-\rho/3$ 及足够大的固定奇数 $m$ 成立，$C_3$ 不依赖 $m$。固定格宽不要求空隙。因 $d\lesssim\delta$，取 $m$ 足够大，几何求和即为 $O(\delta^{\eta_1})$。

## 远处的几何余量

取小固定 $\alpha>0$ 使 $\rho>3-\alpha$ 且 $1+2\alpha<3-p$。在 $r$ 以下的二进半径中选最大化 $X_t/t^{1+\alpha}$ 的 $t$。它是二荷合格半径，见[两方向纪录 (1)](../winding/record.md#两方向的纪录传递)，且 $g_t\gtrsim g_r(r/t)^{2-\alpha}$。于是
$$
  \frac{b_t g_R}{g_t b_R}
       \lesssim (R/t)^p(r/R)(t/r)^{2-\alpha}
       \lesssim (R/r)^{p-1}
       \lesssim D^{(1+\lambda)(p-1)} .                              \tag{3}
$$
在 $C_2 r$ 近区以外用 $t$ 格子作[远处换端 (6)](../axis/marked.md#远处换端的半径可以进一步向内)。具体地，当前停点 $u$ 及未读端点 $b$ 满足对每座 $t$ 格胞 $J$，
$$
       \int T(J)\,d\mu^*_{ub}\lesssim
            g_R\frac{b_t}{g_t}\sum_{z\in 5J} G^*(u,z).
$$
此处星号取真实未用振幅，$C_2$ 足够大即有完整邻域。若 $t$ 有界，可直接由 $C^*(2z-u-b)\le G^*(z,u)G^*(z,b)$ 和 $G^*(z,b)\lesssim g_R$ 得出。若 $r_*$ 有界，直接取 $t=1$，对所有 $z$ 使用后者。此时 $R\lesssim D^{1+\lambda}$，故 (3) 也成立。

将已读段积回，反读 $z\to a$ 的普通桥，旧标记在距 $z$ 至多 $C s$ 内，且已到过距 $z$ 至少 $hR/2$ 的点。按[近臂迟返 (6)](../axis/palm.md#一条臂的迟返)的镜像证明，在距 $z$ 为 $l$ 的一点以
$C g_R\sqrt{B(1\vee l)B(hR)}$ 支付。这只用 $a$ 距 $z$ 在 $[c'R,C'R]$，$h$ 的依赖全在 $B(hR)$，详见[可变首达半径](../virial/latency.md#中间半径)。用 $B(hR)\lesssim h^{-p} b_R$ 及 $\sum_{l\lesssim s}l^3\sqrt{B(l)}\lesssim s^3\sqrt{b_s}$，后者按二进分壳。对 $O(R^3)$ 个 $z$ 求和并除回 $g_R\Gamma_R\Gamma_s$，得到远区在 (2) 左侧中的贡献至多
$$
     C h^{-p/2}\frac{b_t g_R}{g_t b_R}\sqrt{b_R/b_s}
       \lesssim h^{-p/2}D^{(1+\lambda)(p-1)-1/2}.
$$
指数严格为负。合并近区得 (2)，$\delta$ 有固定正下界时直接用全程矩即可。对固定 $x_v=x$ 且两枚端窗均稠密时，还可按[同时平移标记与端窗](../axis/inner.md#取回给定标记)将 (2) 的左端限制在 $x$ 并额外乘 $R^3$，右端不变。
