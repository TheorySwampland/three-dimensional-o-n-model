# 一端很远时裂腿四点的小值集

**研究推导，待复核。** 三维零场最近邻自由 XY，$\beta_\chi$。取[同一批纪录](slope.md)的 $s,R$，$s/R$ 充分小。取[真二荷纪录](chain.md)的 $k\in\mathcal K$，另取 $k\le l\le c_1s$，$c_1>0$ 充分小。设 $|x-z|\asymp s,\ |y-z|\asymp R$。记
$$
    F(u,v)=C(x+y-u-v),\qquad D=a_R b_s,\qquad
    J=l/k,\qquad 0<t\le1 .
$$
$F$ 是实际的四点，$a,b,\Theta$ 均取上述两处的记号。则任意固定 $0<\nu<1$ 都有
$$
 \boxed{\quad
    l^{-3}\#\{w:l\le |w-z|<2l,\ F(z,w)\le t D\Theta_k\}
                       \ \lesssim\ J^{1-\nu} t^\nu .
       \quad}                                                        \tag{1}
$$
这里 $x,y,z$ 无需平均，不要求全格距收敛，也不假定中间半径全部是真二荷纪录。要点是把[两团估计 (5)](../exact.md#直接标记通往指定负腿的一条路)的测试位置**限制到小值集自身**。

## 远端不同尺度

在 $z$ 的 $4l$ 邻域内，
$$
     F(v,v)\asymp D,\qquad
     c D\le F(u,v)\le C J D\Theta_k .                               \tag{2}
$$

第一式由[无穷远三角](../drift/cone.md#小锥和两端)，因为 $G_{xv}\asymp a_s,\ G_{yv}\asymp a_R$，普通单臂从 $v$ 访 $x$ 的质量除以 $G_{xv}$ 与 $1/\Theta_s$ 可比，访 $y$ 对应 $1/\Theta_R$，而 $\Theta_s/\Theta_R\lesssim(s/R)^\delta$。第二式下界用[裂腿三角 (3)](../pole/split.md#裂腿三角和短段)将 $F(v,v)$ 在 $u$ 处分为两项。上界由[以真二荷纪录接链 (3)](../axis/scale.md#在一个二荷纪录处接链)，因 $\Theta_k/\Theta_s$ 可取充分小。

## 对准小值集的一段

固定 $w$ 在 (1) 的小值集中，记 $\mu$ 为[直接标记](../exact.md#直接标记通往指定负腿的一条路)中从 $x,y$ 至 $z,w$ 的单层配对测度，质量在热力学极限为 $F(z,w)$。令 $P_v$ 为终接 $w$ 的路径在 $v$ 的接合数除以 $2+2d(v)$，其中 $d(v)$ 为该点总配对数。取 $\epsilon>0$ 固定充分小，$E$ 为 (1) 中同一小值集在
$$
             1\le |v-w|\le\epsilon k
$$
内的任意部分。令 $T=\sum_{v\in E}P_v$。对每个 $v\in E$，

$$
  c a_k D\le C\limsup_{\rm vol}\int P_v\,d\mu
                              +C B_{|w-v|} F(z,v).                 \tag{3}
$$
事实上在[两团估计 (4)–(5)](../exact.md#直接标记通往指定负腿的一条路)中将 $u,v,y$ 依次换为本页的 $z,w,v$，两枚远腿取 $x,y$。有
$$
 \begin{aligned}
 C(x+w-z-v)&\ge G_{xz}G_{wv}-G_{xv}G_{wz}
                              \ge 2G_{xv}G_{wz}+c a_s a_k,\\
 F(v,v)C(x+w-z-v)&\le G_{xv}C(x+y+w-z-2v)+C(2v-x-w)F(z,v),\\
 C(x+y+w-z-2v)&\le F(v,v)G_{wz}+4\limsup_{\rm vol}\int P_v\,d\mu .
 \end{aligned}
$$
首行因 $G_{wv}\gtrsim a_k/\epsilon$，而 $|w-z|\ge k$。第二行最后的三点用[近尺度任意的上界 (3)](../../non-gaussianity/twoplane/regular.md#结论)得 $C(2v-x-w)\lesssim a_s B_{|w-v|}$。合并即有 (3)。求和时直接在有限盒内加起所有 $P_v$ 再取上极限。由 $\rho<3$ 和 $k$ 的纪录性，
$$
       |E| a_k D\lesssim\limsup_{\rm vol}\int T\,d\mu
                                  + C t k^3 a_k D .               \tag{4}
$$

## 近标的高次矩

取奇数 $m$ 使 $m(3-\rho)>3$，$1-1/m\ge\nu$。有
$$
       \limsup_{\rm vol}\int T^m\,d\mu
             \lesssim J D\Theta_k\,(k^3 b_k)^m.       \tag{5}
$$
以下给出[不等宽近标 (6)](../exact.md#不等宽时的标记矩)在这里的参数。对 $m$ 个互距至少 $d$ 且与 $w$ 相距至少 $d$ 的标记，$1\le d\le\epsilon k$，它们也都与 $z$ 相距至少 $d$。令 $b[d]=(k/d)^\rho b_k$。切出指定次序的磁矩中两个远端为 $x,y$，两个近端为 $-z+w$，另有 $m$ 个交替的双荷，奇位为负。按所引证明，辅助表为 $x-v_0$ 加其余奇位各一枚短偶极，$v_0$ 为第一奇位，$n=(m+1)/2$，短偶极二点 $D'=g(\lfloor d/M_0\rfloor)$，取 $M_0$ 足够大固定，先设 $d$ 足够大。辅助分母下界为 $c a_s (D')^{n-1}$。

从第二远端 $y$ 作差向交换。所引表中仅含一个远端的输出都只含 $x$，故 $A$ 换成 $a_s$。保留两个远端的输出用
$$
               L_0=D,\qquad L=J D\Theta_k
$$
代入原表的 $L_0,L$。

确实抽出两枚远腿连同其近处伙伴后，用 (2) 的上界 $C L$。若两伙伴要保留在同一标点 $v$，则先用 $x-v$ 的辅助表，从 $y$ 交换，得到同点的 $F(v,v)$ 及分点的 $F(v,v')$，分别由 (2) 付 $C L_0,C L$，余下单远端仍是 $x$。这里[单远端的任意固定阶估计 (6)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)只需各近端与 $x$ 的距离均与 $s$ 可比，近端之间至少为 $d$，不要求它们全在 $O(k)$ 内。因 $D'\lesssim a_k (k/d)^\rho$，有 $L_0D'\lesssim L b[d]$，故各次序的贡献至多 $C_m L b[d]^m$。有界 $d$ 时直接抽出两远腿的两枚伙伴，用 $b[d]\gtrsim1$。

用[分格递推](../drift/visits.md#从格胞返回磁矩)，从有界个边长与 $\epsilon k$ 可比且不大于 $\epsilon k$ 的格胞开始。某一格胞按 $P_v$ 的质量独立抽 $m$ 次，另加固定位置 $w$ 作为第 $m+1$ 个位置。若有至少一半的概率出现一对比子胞边长近，则某个子胞承载固定比例的质量。这里涉及 $w$ 的近对只需将 $w$ 附近的至多 $27$ 个子胞分别计入，类似的做法见[单盒占据 (4)](../axis/cell.md#小盒的最高占据)。否则用上面的 $m$ 点估计。于是公比仍由 $m(3-\rho)>3$ 选择，底层用 $P_v\le1$ 和总质量 $O(L)$，得到 (5)。

## 计数

在 (4) 中用 (5)、Hölder 和 $F(z,w)\le tD\Theta_k$ 有
$$
        |E|/k^3\lesssim t+J^{1/m}t^{1-1/m}.
$$
用 $O_\epsilon(J^3)$ 个直径至多 $\epsilon k$ 的格胞覆盖所求壳。每个含小值点的格胞选一枚这样的 $w$，其余小值点取为 $E$。小值集非空时由 (2) 及[单段延拓 (1)](chain.md#真二荷之间)有 $t\gtrsim1/\Theta_k\gtrsim1/k$，故 $k^{-3}\lesssim t^3$，可加回 $w$ 自身。这就给出 (1)。
