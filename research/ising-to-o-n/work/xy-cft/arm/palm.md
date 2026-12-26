# 删路图中带标记根的局部占据

**研究推导，待复核。** [指定三段的乘积下界](odd.md)在任意图上失败。这里给出另一种局部估计。在一张已削弱图上，只求当前小盒内带第一次时间标记的**和**。若桥对一批普通二点的损失很大，它又在本盒停留很少，则这些标记的总质量是原量的小倍数。不预设两根远腿与普通核乘积可比。

## 记号

三维最近邻 $\beta_\chi$ 的有限自由图，已作任意逐边减弱和逐点平方振幅 $q_i\in[0,1]$。边及每枚外腿都乘相应半径 $\sqrt{q_i}$。写 $C,G$ 为当前图的复荷矩及普通复二点，$\mu^q_{ff}$ 为[实际时间](../../os/vector/suffix.md)的普通桥，质量为 $G(f,f)$。$f$ 是任意非负端权。$C(i+j-2f)$ 中 $-2f$ 表示两枚独立按 $f$ 求和的负腿。记
$$
 \begin{gathered}
    A_i=G(i,f),\qquad M_{ij}=C(i+j-2f),\qquad H_i=M_{ii},
       \qquad W_i(u)=C(2i-u-f),\\
             \int T_i\,d\mu^q_{ff}=H_i/2 .
 \end{gathered}
$$
对其它端权 $F$ 也用 $A_i(F),M_{ij}(F),H_i(F),W_i(u;F)$。将桥上的整份绝对时间表 $T$ 删去后，二点记为 $G^{q-T}$。

在整数尺度 $s$ 用全格零场自由态的
$$
  g_s=s^{-3}\sum_{z\in Q_s}G_\infty(0,z),\qquad
  b_s=\sqrt{C_\infty(2\cdot0-2s e_1)},\qquad
  d_s=b_s/g_s,\qquad \Gamma_s=s^3 b_s .
$$
这里 $g_s$ 是盒单位，$Q_s=[-s,s]^3$。以下距离均用最大范数。

## 结论

取 $s$ 为充分大的[联合纪录](../virial/slope.md#两项同时的单向比较)，令 $B$ 是边长 $s$ 的格块，$P$ 是以其中心为心的半径 $5s$ 盒。在 $P$ 内另取两座边长 $\lfloor s/4\rfloor$ 的格块 $V_1,V_2$，与 $B$ 及彼此距离均至少 $s$。$V=V_1\cup V_2$。以 $\operatorname{av}$ 表均匀平均。定义两项误差之和
$$
   E(q)=\operatorname{av}_{i,j\in P}
                 \frac{G_\infty(i,j)-G(i,j)}{g_s}
     +\operatorname{av}_{w\in B,u\in V_1,v\in V_2}
          \frac{(C_\infty-C)(2w-u-v)}{b_s g_s}.
$$
在 $B$ 的每个 $i$ 取一组 $P_i\subset B$，$|P_i|\ge\lambda s^3$，$\lambda>0$ 固定。把桥在 $B$ 中的质量及一批余图响应写为
$$
   D_B=\sum_{i\in B} T_i,\qquad
   J_i=\operatorname{av}_{w\in P_i,y\in V}G^{q-T}(w,y).
$$
有只依赖于模型及纪录参数的 $\eta>0$。对每个 $\lambda$ 存在 $\delta>0,C_\lambda<\infty$，使 $E(q)\le\delta$ 时
$$
 \boxed{\quad
    \sum_{i\in B}\int T_i\,
      \mathbf1_{\{D_B\le u\Gamma_s,\ J_i\le\eta g_s\}}
                  \,d\mu^q_{ff}\le C_\lambda u\sum_{i\in B}H_i .
 \quad}                                                             \tag{1}
$$
可以在 $J_i$ 中用 $G^{1-T}$ 替代 $G^{q-T}$ 并补全其它边，因为这样只缩小事件。$P_i$ 例如可取 $B$ 与较小固定倍率环带的交。$\eta$ 不随这一倍率趋零。结论用到的全格估计只有 $P$ 上二点行和、在固定比例距离处的上下界和[分离处的二荷三点下界](../../embedding/association/harmonic-bridge.md#结论)。

## 可用位置

选小的常数 $\epsilon_1$，令 $U\subset P$ 包含且只包含满足
$$
         \operatorname{av}_{j\in P}(G_\infty-G)(i,j)
                                      \le\epsilon_1 g_s
$$
的点。把 $\delta$ 取小可使 $P\setminus U$ 占比任意小，并使 $|P_i\cap U|\ge 0.99 |P_i|$。在 $U$ 上 $q_i\gtrsim1$，因为
$G(i,j)\le\sqrt{q_i}\,G_\infty(i,j)$。有
$$
                 A_i\gtrsim\operatorname{av}_{j\in U} A_j
                                      \qquad(i\in U).               \tag{2}
$$
具体地，按[只要求好行](../drift/occupation.md#仅要求好行)的双副本访问，在 $i$ 到一枚真实端点的开迹上数 $j\in U$、$|j-i|\ge c_1s$、$G(i,j)\ge c_1 g_s$ 的访问，总数记为 $N$，符合的集合记为 $U_i$。用一访和二访，末端最后按 $f$ 求和，则
$$
       \int N\gtrsim g_s\sum_{j\in U_i} A_j,\qquad
       \int N^2\lesssim g_s^2 |P|\sum_{j\in U_i} A_j .
$$
确实二访上界中先到 $j$ 后到 $k$ 的一项至多 $C G(i,j)G(j,k) A_k$，$q_j,q_k$ 有正下界，$G(i,j)\lesssim g_s$，中间二点用行和。Cauchy 给
$A_i\gtrsim |P|^{-1}\sum_{j\in U_i}A_j$。取 $c_1,\epsilon_1$ 足够小，使每个 $U_i$ 含 $P$ 的九成位置。对 $U_i$ 中每个 $j$ 再用一次，由对称性 $|U_i\cap U_k|\ge0.8|P|$ 得 (2)。不需 $P\setminus U$ 上的 $A_j$ 很小。

除 $B$ 内至多 $\lambda s^3/10$ 个点外，每个 $w$ 都在 $U$ 中且有一集合 $E_w\subset V\cap U$，满足
$$
    |E_w|\gtrsim s^3,\qquad
      G(w,y)\gtrsim g_s,\quad A_y\lesssim A_w,\quad
                       W_w(y)\gtrsim b_s A_w\qquad(y\in E_w).       \tag{3}
$$
确实，若 $w$ 在第二项误差中的内平均足够小，则正比例的 $u,v$ 对有
$C(2w-u-v)\gtrsim b_s g_s$。对这些对还可同时要求两点在 $U$，$G(w,u),G(w,v)$ 都达到下界，且 $A_u,A_v\lesssim A_w$，由 (2) 及 Markov 只需剔除小比例。由同号三角
$$
     C(2w-u-v) A_w
          \le W_w(u)G(w,v)+W_w(v)G(w,u),
$$
每对至少一端符合要求。$\delta$ 可随 $\lambda$ 缩小，(3) 中各常数与 $\lambda$ 无关。若整个 $U$ 上 $A_i=0$，下文涉及这些位置的 $M_{wy}$ 一律为零，可直接略过相应估计。

## 一行同号裂腿

对满足 (3) 的 $w$ 有
$$
                  \sum_{y\in E_w} M_{wy}\lesssim s^3 H_w/d_s .     \tag{4}
$$
沿用[局部同号比较](../amplitude/split.md#一个局部比较)的背景开迹。为涵盖任意端权 $f$，将它通过强度 $\tau f$ 接到一个新的普通点 $o$，随后送 $\tau\downarrow0$。外腿振幅先吸收入耦合，内部 $w,y$ 的振幅均有正下界。以 $o-w$ 为背景，从 $o$ 到 $w$，用[背景一访、二访](../../switch/background.md#定理)。
记访问权为 $1/W_w(y)$，$F_{yz}=C(f+y-w-z)$。Cauchy 得
$$
       \left(\sum_{y\in E_w} M_{wy}\right)^2
          \lesssim H_w \sum_{y,z\in E_w}
                          \frac{M_{wy} F_{yz}}{W_w(y)} .
$$
具体地，不计有界的点振幅因子，背景分母、一访两分子、双访的中间分子及总质量的分子，分别是
$$
      \tfrac\tau2 A_w,\quad
      \tfrac{\tau^2}8 M_{wy},\quad \tfrac\tau2 W_w(y),\quad
      \tfrac\tau2 F_{yz},\quad \tfrac{\tau^2}8 H_w
$$
加高阶项，均由 $o$ 处总荷守恒。将一访平方与二访乘总质量比较，除掉共同阶次并取极限，即得上式。对固定 $y$，普通 Wick 给
$$
    F_{yz}\le A_w G(y,z)+A_z G(y,w),\qquad
                  \sum_{z\in E_w}F_{yz}\lesssim A_w s^3 g_s .
$$
合并 (3) 即得 (4)。

## 用余图的二点损失求和

在不满足 (3) 的位置把 $E_w$ 置空。定义非负量
$$
   Z(T)=\frac1{s^6g_s}\sum_{w\in B}\sum_{y\in E_w}
                              [G(w,y)-G^{q-T}(w,y)] .
$$
[保留一条配对 (2)](../pressure/mass.md#在原测度保留一条配对)及 (4) 给
$$
       \int Z(T)\,d\mu^q_{ff}
          \le \frac1{2s^6g_s}\sum_{w\in B}\sum_{y\in E_w}M_{wy}
          \lesssim\frac1{\Gamma_s}\sum_{w\in B}H_w .                 \tag{5}
$$
若有任一 $i$ 满足 $J_i\le\eta g_s$，则只保留 $w\in P_i$ 已有
$Z(T)\ge c |P_i|/s^3\ge c\lambda$，由 (3) 与 $\eta$ 充分小，且剔除点数至多 $|P_i|/10$。因此在 (1) 左边先对 $i$ 求和，逐路至多为 $C\lambda^{-1} u\Gamma_s Z(T)$，结合 (5) 即得。特别可取 $C_\lambda=C/\lambda$。

此处只对候选标记在 $B$ 内求和。$f$ 可以任意远，读出所有 $A_i$ 的比较仅在 (3) 用到，最后右侧直接是当前图中整个标记质量的常数倍。
