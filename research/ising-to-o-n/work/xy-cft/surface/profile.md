# 任意半径上的两腿系数与一次访问

**原格推导，待复核。** 在三维最近邻 $\beta_\chi$ 零场自由 XY，取[二荷的格点系数](point.md) $\Lambda$。令 $P(x)$ 为[普通无限臂的一访](../drift/cone.md)，$P_r=P(r e_1)$。记
$$
 \begin{gathered}
      X_r=\sum_{Q_r}G,\qquad a_r=X_r/r^3,\quad b_r=\sqrt{K(r e_1)},\\
      A_r=\max_{s\le r}(s/r)^\rho a_s,\qquad
      B_r=\max_{s\le r}(s/r)^\rho b_s,\qquad 3/2<\rho<3 .
 \end{gathered}
$$
最大值在二进半径取，下文 $r$ 也先取二进。无须在 $r$ 有任何增长纪录。则
$$
   \boxed{\qquad
      \frac{A_r}{B_r}\lesssim_\rho
                     \Lambda(r e_1)\lesssim \frac{a_r}{P_r}.
          \qquad}                                                   \tag{1}
$$
特别 $\Lambda(r e_1)\gtrsim r^\delta$ 对某个 $\delta>0$，见[荷比包络 (1)](../virial/ratio.md)。$\Lambda$ 非降沿轴且次可加，所以 (1) 对一般整数半径也成立，右端可改用之前一档的上界或直接证明。

在任意固定 $C$ 下，若 $B_r\le C b_r$，则
$$
             \Lambda(x)\asymp a_r/b_r\qquad (|x|\asymp r)            \tag{2}
$$
由[壳的比较 (3)](../../embedding/association/residence-power.md#结论)与[位移的比较 (3)](point.md#平移不变的系数)。这里二荷纪录的幂可以大于 $3/2$，不要求二荷核在该半径的接触邻域一致可积。同时有每一环上的估计
$
                 r\lesssim
     \sum_{r/8\le|x|\le r/4}\Lambda(x)P(x)\lesssim X_r
                       \qquad(r\ge 8).                              \tag{3}
$

## 一条带背景的开迹

取远点 $w=R e_1$，只让 $R$ 走[有正增长的二荷纪录](record.md)。在背景 $w-o$ 上用[一访与二访 (1)](../../switch/background.md#定理)，取从 $w$ 到 $o$ 的开迹并归一化为概率。可先固定位置在有限盒算，送体积到无穷时事件保留所需不等式。访问固定格点 $z$ 的概率为
$$
          \frac{F(2w,o+z)}{K(w)}
                    \frac{F(2o,w+z)}{G(w)}
                           \longrightarrow \Lambda(z)P(z).
$$
故 (3) 左边由路必穿过该环而得。

令 $E=\{z:r/8\le|z|\le r/4\}$。对在 $E$ 所访不同点数用 Cauchy，再用二访界。所用两访问间的核至多为
$$
         C(w-o+z-z')/G(w)
              \le G(z-z')+G(z)\,G(w-z')/G(w).
$$
由普通二点的固定平移比趋一，得
$$
       \left(\sum_E\Lambda P\right)^2
          \le 4\sum_{z,z'\in E}
               \Lambda(z)\big(G(z-z')+G(z)\big)P(z')
                 \lesssim X_r\sum_E\Lambda P .
$$
末步因 $\Lambda(z)\asymp\Lambda(z')$ 于该环上。由此得 (3)。又 $|z|_1\le r$，故由[普通一访的向内比较](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)，$P(z)\ge P_r$。代回 (3) 得 (1) 右半。

## 远标以后的一次近访

先取一个普通纪录 $s$，即 $a_s=A_s$，记 $a=a_s,\ b=B_s,\ \ell=\Lambda(s e_1)$。这里 $b$ 不必与 $b_s$ 可比。则
$$
                           a\lesssim b\ell .                        \tag{4}
$$
取 $s$ 充分大，$w=R e_1$ 如上，$R$ 可依 $s$ 取得任意大。写 $A=a_R,\ B=b_R$。所有距原点 $O(s)$ 的 $i,j$，有
$$
         K(w-i)\asymp B^2,\qquad
         H_{ij}(w)=C(2w-i-j)\lesssim B^2\ell .
$$
第二式用[固定标签的系数](point.md#平移不变的系数)，先固定 $s$ 后取 $R$，只有有限多个 $i,j$。上界常数不依赖 $s$，因为 $\Lambda(i-j)\lesssim\ell$。另外 $G(u)\asymp a$ 在 $|u|\asymp s$ 上成立，由 $a_s=A_s$ 的历史幂 $3-\rho>0$ 及轴向对数凸性得出。

用[远标和近标 (4)](../endpoint/fusion.md#一个保留四点代价的两尺度估计)的构形，以 $2s e_1,o$ 附近两点 $u,v$ 作普通桥两端。按[任意奇数次近访问](../drift/visits.md#标记与要估的磁矩)，在 $w$ 作一次远标，记所得测度 $\nu_{uv}$，总质量为 $H_{uv}(w)/8$。在 $D_v=\{x:\epsilon s\le |x-v|\le2\epsilon s\}$ 累计远标以后的接合量，记为 $T$，$\epsilon$ 充分小固定。反向六点交换给
$$
         a B^2\lesssim s^{-3}\limsup_{\rm vol}\int T\,d\nu_{uv}
                                      + b B^2\ell .                 \tag{5}
$$
这里普通四点的下界只用 $G(v-x)\gtrsim a/\epsilon$，见[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)。误差另一因子 $H_{wv}(x)\lesssim A b$ 由[任意近距的一访界 (1)](../../embedding/association/residence-power.md#结论)。因此 (5) 不要求 $s$ 是二荷纪录。

取奇数 $m\ge3$ 使 $m(3-\rho)>3$。一切 $R$ 充分大时有
$$
          \limsup_{\rm vol}\int T^m\,d\nu_{uv}
                            \lesssim B^2(\ell+a/b)(s^3 b)^m .        \tag{6}
$$
这是[近访的两个费用 (7)](../virial/ratio.md#补齐另一侧的真二荷)用实际远二荷的两根伙伴界代替 $W^2 q_j$。具体地，取互距至少 $l$ 的 $m$ 枚近标。赋
$$
        a[l]=a(s/l)^\rho,\quad b[l]=b(s/l)^\rho.
$$
在[一枚辅助远边的交换表 (7)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)中，只有一枚远普通腿的那一栏仍付 $A$ 乘各近腿费用。该处 (6) 只须各小尺度二荷受 $b[l]$ 控制、普通短偶极 $D\lesssim a[l]$，正由两个历史最大值得到。含一枚远二荷的栏中，两位普通伙伴总是近处点，统一付 $C B^2\ell$，而一对同点可付 $C B^2$。于是三行合并、除去辅助分母后，近标乘积的积分至多
$$
        C_m B^2 b[l]^{m-1}\big(a[l]+\ell b[l]\big)
                           = C_m B^2(\ell+a/b)b[l]^m.
$$
有界 $l$ 时直接抽两位伙伴，$b[l]\gtrsim1$。按[格胞递推](../drift/visits.md#从格胞返回磁矩)，级数指数 $m(3-\rho)-3>0$，底层质量至多 $C B^2\ell\,s^3$，由 $b\gtrsim s^{-\rho}$ 吸收，故得 (6)。

在 (5) 使用 Hölder 及 $\nu_{uv}(1)\lesssim B^2\ell$，除去 $B^2 b$ 得
$$
               a/b\lesssim \ell^{1-1/m}(\ell+a/b)^{1/m}+\ell .
$$
故有 (4)。最后任取 $r$，以 $s\le r$ 实现 $A_r=(s/r)^\rho a_s$，则 $a_s=A_s$，$B_r\ge(s/r)^\rho B_s$。所以
$$
          A_r/B_r\le a_s/B_s\lesssim\Lambda(s e_1)
                                      \le\Lambda(r e_1),
$$
即 (1) 左半。未由此推出任一半径上 $P_r\asymp b_r$ 或 $B_r\asymp b_r$。
