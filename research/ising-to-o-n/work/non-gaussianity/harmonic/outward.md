# 无死亡时从开侧远壳逼近常数一

**研究推导，待复核。** 沿[远端投影](project.md#结论)的三维最近邻零场球面、固定有限整数 $N\ge3$、偶周期磁化率端点原温度周期热力学极限、W 和 $3/2<\rho<2$ 的宽二荷纪录共同子列。用磁单位 $G_r$、分离极限 $\mathcal G$、起窗 $u$、镜像终窗 $h$、首达当前行 $\ell$ 和无穷远相对密度 $c$。假定
$$
             \int_{\mathbb R^3}\mathcal G(x)\,dx=\infty .            \tag{1}
$$
按[逆核表示](../polar/jordan.md#参考段及相互奇异)，即势核 $\alpha\mathcal G$ 对应的换时布朗运动无死亡项。比如有[向外正则半径](../blocktilt/horizon.md#结论)时满足 (1)。本页允许球内磁量增长比任意小正幂还慢。

## 结论

对任一固定开侧 $H$，可取一列非负光滑紧支体窗 $k_m$，支撑在 $H$ 内且离原点及边界的距离都趋于无穷，使
$$
        p_m=\mathcal G*k_m\longrightarrow1
          \quad\text{在每个紧集上一致},\qquad
               \sup_m\|p_m\|_\infty<\infty .                         \tag{2}
$$
记 $\mathcal H$ 为从 $u$ 起步到首次入面的全部真实报告，未读本次停留。$\mu_{u,k_m}$ 是普通桥未归一测度，$\mu_{u,\infty}$ 是对起点格胞权 $u\,d\mu$ 混合的无限桥。则
$$
      \boxed{\qquad
        \lim_{m\to\infty}\limsup_r
             \big\|\mu_{u,\infty}|_{\mathcal H}
                   -\mu_{u,k_m}|_{\mathcal H}\big\|_{\rm TV}=0 .
        \qquad}                                                     \tag{3}
$$
包括无限桥未能入面时的位置，另加一枚失败符号。按[入口测度](../onset/atom.md#记录与条件能量)的约定，在任何足以读取 $c,\ell$ 的首达报告共同极限中，
$$
                   c=\nu_\omega(\overline H)
                      \qquad\mathbb P_{u,h}\text{ 几乎处处}.          \tag{4}
$$
$\nu_\omega$ 用 $\int p_h\,d\nu_\omega=1$ 规范。这也给出 $c$ 在 $\mathbb P_{u,h}$ 下的一致可积性，未要求 $\nu_\omega$ 是点质量。

另从真点零起步，$\mathcal H_{A r}$ 表到首次出格点盒 $Q_{A r}$ 的全部资料。对任何固定 $A<\infty$，用同一批窗有
$$
     \boxed{\qquad
        \lim_{m\to\infty}\limsup_r
             \big\|\mathbb P_{0,\infty}|_{\mathcal H_{A r}}
                           -\mu_{0,k_m}|_{\mathcal H_{A r}}\big\|_{\rm TV}=0 .
          \qquad}                                                   \tag{5}
$$
$k_m$ 的格点磁窗按 $r$ 级单位，真点零用 $1/\sqrt{g_r}$ 单腿。全变差按绝对值积分。

## 一列带权球

对 $j\ge1$，写 $s_j=2^j$，
$$
          D_j=s_j^3\mathcal G(s_j),\qquad
          M_j=\int_{|x|_2\le s_j}\mathcal G(x)\,dx,\qquad
          w_j=D_j/M_j .
$$
由单调性，$D_j\lesssim M_j-M_{j-1}\lesssim D_{j-1}$ 且 $w_j$ 有界。因此 (1) 给 $\sum_j w_j=\infty$，例如将 $M_j/M_{j-1}\le1+C w_{j-1}$ 取对数。留下满足
$$
                      \mathcal G(s_j/4)\le C_* \mathcal G(s_j)
$$
的指标，$C_*$ 为充分大绝对常数。因为其余每项 $w_j\le (64/C_*)w_{j-2}$，留下的指标仍有发散的权和。

设开侧方向为 $e_1$。对保留指标取球 $B_j$，中心沿该方向距原点 $3s_j/4$，半径 $s_j/16$，球内的均匀概率密度记作 $\chi_j$。所有指标可以在任意晚的尾段内。按 $j$ 模一个充分大常数分组，取权和发散的一组。在这组内取任意有限段，写
$$
       \chi=\sum_j w_j\chi_j,\qquad W=\int\chi,\qquad
       C(z,z')=\frac{\mathcal G(z-z')}{2}
                          \left(\frac1{\mathcal G(z)}
                                   +\frac1{\mathcal G(z')}\right)
                =\tfrac12+E(z,z').
$$
$E$ 对 $\chi\,dz$ 的绝对行和有与所取段无关的上界。确实在本球，积分上界为 $C w_j M_j/D_j\le C$。若 $z\in B_j,\ z'\in B_l,\ l<j$，则
$$
          \left|\frac{\mathcal G(z-z')}{\mathcal G(z)}-1\right|
             +\frac{\mathcal G(z-z')}{\mathcal G(z')}
                              \le C\,s_l/s_j .
$$
第一项在 $|z|\asymp s_j$ 处用正 Yukawa 混合逐项求导，$|\mathcal G'|\lesssim \mathcal G(s_j/4)/s_j$；第二项用 $t\mathcal G(t)$ 不增。对更外的球交换两点。故可作几何求和。

令 $\gamma=W^{-1/2}$，使用
$$
         c^+=\sqrt{\gamma\chi},\qquad
         c^-=\sqrt{\gamma\chi}/\mathcal G .
$$
$W$ 充分大即有[投影所需的正底](project.md#结论)。如[向内球 (4)](shell.md#在一侧选许多球)，对应非负终窗为
$$
          k(z)=\frac{\gamma\chi(z)}{2\mathcal G(z)}
                    \frac{(I+\gamma E)^{-1}1(z)}
                         {1+\frac\gamma2\int (I+\gamma E)^{-1}1\,\chi}
              =(1+o(1))\frac{\chi(z)}{W\mathcal G(z)} .
$$
误差对球集一致，因最大模范数下 $(I+\gamma E)^{-1}1=1+O(\gamma)$。让所取段的最小球距及总权均趋于无穷。任一固定紧集上的势趋一，仍用前面的导数界。

势也全空间一致有界。对任意 $x$，$s_j$ 与 $|x|$ 相差超过四倍时，比值 $\mathcal G(x-z)/\mathcal G(z)$ 在球上有统一上界。其余只有固定个球，每个至多付
$$
         \frac{C w_j M_{j+3}}{W D_j}\lesssim W^{-1},
$$
这里用 $M_{j+3}\le 8^3 M_j$。每份 $k$ 固定后可用光滑非负窗从一次范数逼近，保持支撑在原球的稍大邻域内。由有界性和核局部可积，把卷积分成小球和球外即可同时使势误差全空间一致趋零。每份固定支撑与起点有正距，故相应桥测度的一次误差在格距上极限也可任意小。取趋零的逼近误差即得 (2)。

## 首达资料

使用[确定的终窗下界](shell.md#确定的终窗下界)中 (3) 的论证，在原来的分片连续窗上有
$$
       \limsup_r\sup_{0\le J\le1}
                 \left(\int J\,d\mu_{u,k}-\int J\,d\mu_{u,\infty}\right)
                  \le0
$$
对每个固定球段成立，$J$ 只读 $\mathcal H$。两测度的总质量之差按 (2) 在两重极限趋零，故省去光滑逼近的趋零误差后得 (3)。在 $\mathbb P_{u,h}$ 的联合聚点中，[远端投影 (1)](project.md#结论)，给
$$
                    c\ge\ell(k)=\int p_k(z)\,d\nu_\omega(z)
$$
对原来的可数窗段几乎处处成立。由 (2) 及 $\nu_\omega$ 有限，得 $c\ge\nu_\omega(\overline H)$。由[入口测度的总质量 (1)](../overlap/sweep.md#真前缀和首次观测)，后者对未归一报告测度积分等于 $\int u$。确实过程无死亡且几乎必然进入开半空间。取第一坐标整数时刻的对称独立增量，非退化且无原子，按[最大位置分解](../replica/hazardwall.md#位移和单段生存)即知从任一固定负坐标出发有限时内越过零的概率为一。$c$ 的格点积分至多是无限桥的总质量，趋于 $\int u$。非负性和 Fatou 因此给出 (4) 及一致可积性。

最后将入面放在 $x_1=A+2$，用支在原点半径 $\epsilon<1/4$ 内的平滑概率起窗。所有球距可从任意晚的尾段开始，设计本身不变。把 (3) 中的资料限于从各自起点首出 $Q_{Ar}$，未入面时的影响在两重极限趋零。按[真点平移](shell.md#确定的终窗下界)，对固定一份球段先取格距、再令起窗缩小，即回到零点。为明确次序，先对每一固定分片连续窗 $k$ 得到同 (2) 的单向界，随后才按 (2) 取球段极限。未能入面的无限桥对单向界无损。由此得 (5)。
