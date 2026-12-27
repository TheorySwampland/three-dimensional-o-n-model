# 以另一枚远端控制重叠窗的相对误差

**研究推导，待复核。** 取[全分量双弱腿](boundary.md#结论)的三维零场最近邻球面、$N\ge3$ 固定有限、偶周期磁化率端点原温度周期热力学极限 $\pi$，假设 W。仍取 $r\ll s$ 的二进宽二荷纪录，$3/2<\rho<2$，内磁核有向外正则半径。写 $d_r=b_r/g_r,\ \theta=d_s/d_r$。本页对 $s$ 级大窗不作避开原点的要求。

## 结论

取非负内概率窗 $f$，为 $r$ 级固定有界紧支密度的格胞权。在 $Q_{Cs}$ 上取任意非负窗 $h$，满足
$$
                 h_i\le C/(s^3g_s),\qquad G(f,h)\asymp1 .
$$
以 $R_j(h)=\pi[z_h^j\bar z_f^j]/j!$ 表实际系数。沿子列以[分离壳窗](boundary.md#弱远幂按二荷比的幂归一)选
$\ell_j=\lim\lambda_j(r,s)/\theta^{j-1}$，$j\ge1$，则
$$
        \boxed{\qquad
             \frac{R_j(h)}{\theta^{j-1}G(f,h)^j}\to\ell_j
                           \qquad(j\ge1).
                   \qquad}                                        \tag{1}
$$
$\ell_1=\ell_2=1$。系数不依赖内外窗的选择，$\theta\to0$ 也如此。在[大窗平滑](../frame/escape.md#固定倍率的平滑)中，允许将内窗移到 $Q_{Cs}$ 各个中心，再把大窗按当地的 $G(f,h)$ 归一。(1) 对中心一致。

先明确分离壳窗下的独立性。内窗独立性正是所引弱远幂的结论。对外窗独立性，在外尺度磁单位下，以 $Y=\bar z_f/\sqrt{g_s}$ 作一根内端标签。$Y$ 在外尺度的行是 $\mathcal G_s$ 的原点行，$\mathcal G_s$ 为外磁核极限。对 $s$ 级分离区域内格点及有界密度普通窗 $v$，有
$$
   \frac{\pi[Y^2 S_s(v)^2]}{2\theta}
       =K_s(f,v)^2+o(1),\qquad
   S_s=z/\sqrt{g_s},\quad K_s=G/g_s
$$
其中误差式对有界密度窗使用，格点核只用逐点上界。前者是[双弱腿 (1)](boundary.md#结论)及极化，后者用[两团上界](../onset/pin.md#结论)。对于小质量窗先按质量分类。按[三层相乘中核行的单侧输入](scaled.md#单侧输入与两个小量)，每个 $Y^j/\theta^{j-1}$ 的反号 $j$ 阶响应只看 $K_s(f,v)$ 的 $j$ 次幂。该侧的证明只涉及当前两层，向内扇面在外核上不需要向外正则性。因此在一组壳窗的共同聚点取任一份固定光滑窗定常数即可。换算时取 $v=g_s h$，此时 $Y S_s(v)=\bar z_f z_h$。

## 正参照窗

固定一份 $s$ 级正壳窗 $e$，其总质量可比于 $1/g_s$。置
$$
    a(v)=G(f,v),\qquad
                B(u,v)=\pi[z_u z_v\bar z_f^2]/2 .
$$
$a(e)\asymp1$。由[一访矩阵](../traceaxis/active.md#一访的矩阵)，在 $\ker a$ 上 $B$ 非正。用 $v-a(v)e/a(e)$ 作测试，得到对非负 $v$
$$
             B(v,v)\le2\frac{a(v)}{a(e)} B(e,v).                   \tag{2}
$$
这一步的好处是右边只须一个外端保持远距。

令 $h_0$ 为 $h$ 在 $Q_{\epsilon s}$ 内的部分，$\epsilon>0$ 先固定。写 $\gamma=3-\rho$。有
$$
 \begin{aligned}
     a(h)&\lesssim1,\quad &a(h_0)&\lesssim\epsilon^\gamma,\\
     B(e,h)&\lesssim\theta,\quad
                 & B(e,h_0)&\lesssim \theta\epsilon^\gamma .
 \end{aligned}                                                       \tag{3}
$$
第一行是[普通增长 (1)](../twoplane/regular.md#结论)的格胞和。为证第二行，用[团平均 (5)](../onset/fuse.md#团平均与逐点界)于 $e$ 的实际位置和另一端的任意格点。若 $f$ 支撑较大，则先将 $r$ 增大固定二进倍数，$d_r$ 仍可比。该式的普通锚点由 $e$ 的真实位置担任，在所需 $O(r)$ 盒上普通行可比于 $g_s$。右边只需固定有限个 $|y|=O(r)$ 的真根，每个读数另付 $C/d_r$。对 $|u|\le Cs$ 和 $v$ 在 $e$ 的支撑中有
$$
       \pi[z_v z_u\bar z_y^2]
               \lesssim g_s b_s
                 \big(s/(1+|u-y|)\big)^\rho
$$
由[一近一远 (3)](../twoplane/regular.md#结论)，必要时扩大 $s$ 固定倍数。对 $u$ 求和，再按 $e$ 求和，并除 $d_r$ 即得 (3)。上述常数在 $\epsilon$ 充分小后与之无关，格距可随 $\epsilon$ 再取充分晚。

取 $v=h+\epsilon^{-\gamma}h_0$，(2)–(3) 给 $a(v)\asymp1,\ B(v,v)\lesssim\theta$。于是按[负实根的 Newton 比较](doubleweak.md#两个小量可以同时提取)有 $R_j(v)\lesssim_j\theta^{j-1}$。展开的系数非负，保留至少一枚来自 $h_0$ 的腿，得
$$
         0\le R_j(h)-R_j(h-h_0)\lesssim_j
                                      \epsilon^\gamma\theta^{j-1}.
$$
分离的 $h-h_0$ 有 $a(h-h_0)=a(h)+O(\epsilon^\gamma)$，按第一节先送格距，再送 $\epsilon\downarrow0$ 即证。对移动中心，以其为原点用相同证明，故一致。
