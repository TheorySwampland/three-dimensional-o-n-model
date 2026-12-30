# 实投影严格提高磁荷一的第二能级下界

**条件定理，研究推导待复核。** 沿用[中性偶谱隙](gap.md)的前提与记号。三维最近邻自由 XY 在 $\beta_\chi$ 有非零全格距磁场极限 W、磁场共形律 C、标准柱曲率界 H 及 $B_J>0$。在纯磁径向空间，记 $h=\Delta$，$y=D_2$，设 $M_1$ 为荷一的第二能级，计重数。则
$$
                         M_1>y-h .                                  \tag{1}
$$
弱不等式由[差荷行列式 (3)](../surface/determinant.md)给出。下文仅用实投影与内部流，不加应力张量前提。

## 保留两层均奇的扇区

反设 $M_1=y-h$。由 H 的[径向体积界](../stress/volume.md)这是有限重本征值。取两份独立磁场，保留共同反号为偶、交换两层为奇、两层共同内部反射为偶的空间 $\widetilde{\mathcal K}$。与[中性偶谱隙](gap.md#正锥的两个端)不同，这里只要求共同反号。记 $D_\otimes=D\otimes1+1\otimes D$。每层各自为偶的部分在能量 $y$ 以下为空，在 $y$ 处由中性偶谱隙只余
$$
 A=\frac{Y_c\otimes\Omega-\Omega\otimes Y_c}{\sqrt 2},
 \qquad Y_c=\frac{Y+\bar Y}{\sqrt 2}.
$$
两层均奇时，每层绝对值为三或以上的荷至少需能量 $3h$，合计至少 $4h>y$。在荷 $\pm1$ 的两个磁底层，唯一的交换奇组合 $Z\otimes\bar Z-\bar Z\otimes Z$ 也在共同内部反射下为奇，故已排除。其余能量至少 $h+M_1=y$。
在 $y$ 处恰是一层磁底态、一层荷 $\pm1$ 的第二能级，均为空间标量。由共同转角 $\pi/2$ 分解为
$$
                  \mathcal L_+\oplus\mathcal L_-,
$$
分别是两层荷同号、异号，转角的作用依次为 $-1,+1$。这部分非空，任取一枚荷一第二态 $E$，将 $Z\otimes E-E\otimes Z$ 与其共同内部反射相加即可。记 $\widetilde\Pi$ 为整个 $\widetilde{\mathcal K}$ 的能量 $y$ 投影。

取两层磁点词的实线性组合投到 $\widetilde{\mathcal K}$，使它在 $\mathcal L_+\oplus\mathcal L_-$ 上有非零投影。点位置可以互异，取实色词即可。按[实投影](gap.md#正锥的两个端)的记号展开为 $U_1,U_2,V_1,V_2$ 的单项式，各自次数满足
$$
             u_1+v_2,\quad u_2+v_1\text{ 均为偶},
                   \qquad v_1+v_2\text{ 为奇}.
$$
各项单独就在 $\widetilde{\mathcal K}$ 内。至少一个单项式去掉系数后有
$$
              \widetilde\Pi P=aA+B_++B_-,\qquad
              B_\pm\in\mathcal L_\pm,\quad
                       \|B_+\|+\|B_-\|>0 .
$$
第二层反号把 $U_1\leftrightarrow -V_2,\ U_2\leftrightarrow V_1$，故给出另一个正单项式，其投影为 $aA-B_+-B_-$。这样一对端可以同时测试两层均奇的部分。

## 反号及转角的两个投影

取[任意符号的小剂量](gap.md#任意符号的小剂量)中相同的 $W(t)$，$t\in\mathbb R$。各项使用偶数个 $Q_+$ 及偶数个 $Q_-$，因此插入与各层反号、共同转角 $\pi/2$ 交换。在 $\widetilde\Pi$ 的像上
$$
  \widetilde\Pi W(t)\widetilde\Pi =
            m(t)\oplus M_+(t)\oplus M_-(t)
$$
为分块自伴。把两端换成上面的两个单项式，在端和中间每份读数之间各留长柱，按底能 $y$ 归一后取投影。原格的实色非负性以及径向传递仍原样成立，这里只更换了有限的端点词和不变子空间。故
$$
  \langle B_+,M_+(t)^{2n} B_+\rangle+
  \langle B_-,M_-(t)^{2n} B_-\rangle
                         \le |a|^2m(t)^{2n}.
$$
左右在 $t=0$ 时还给出 $a\ne0$。左边两项均非负，任择一枚非零 $B_\pm$ 并归一为 $B$。取 $2n$ 次根后，比较 $t=0$ 两侧的导数，得到对任意允许的重叠乘积 $\Phi$，
$$
                   \langle A;\Phi;A\rangle=\langle B;\Phi;B\rangle .
$$
尤其[双流抽取](gap.md#从两种重叠中只取双流)只需一对重叠就给出
$$
   \langle A;\mathcal J(e_1);A\rangle=\langle B;\mathcal J(e_1);B\rangle ,
   \qquad \mathcal J=J_1\otimes J_1-J_2\otimes J_2 .                  \tag{2}
$$
这里 $B$ 的每层只用能量 $h,y-h$ 的向量。在荷 $\pm1$ 的磁词模板中先消去底层再取第二层，余下的有限能带按[有限次能量展开](gap.md#有限次能量展开的使用)作同一加速，故双流配对的操作适用。

(2) 左侧为零。对角项有一层只测流的真空值，交叉项受电荷守恒禁止。在单层荷 $k=\pm1$ 上，设 $P$ 为该荷的 $h$ 和 $y-h$ 两个能级之和。两者均为空间标量，故由球面法向通量的[分离 Ward 式](current.md#正交投影与通量)，
$$
                      P J_i(n) P=\mathrm i B_J k n_i P .
$$
具体地，将矩阵元的法向分量在单位球上平均，球内每一磁词带入其总荷，故得右侧系数乘两端内积。不同能量间的矩阵元也同时为零。于是在 $\mathcal L_\pm$ 的单位向量上，(2) 右侧恰为 $\mp B_J^2$。这与 $B_J>0$ 矛盾，证明 (1)。在此处保留转角的两块分别取正偶次幂是必要的，否则同号和异号荷的双流读数可能抵消。
