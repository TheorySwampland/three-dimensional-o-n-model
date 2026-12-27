# 零场任意改键只读初始图的一访算子

研究推导，待复核。由[被动段的再切割](prefix.md)给出三、四分量共同的零场温度窗口。三分量使用一维实号块，但不要求[实号一访的单调性](scalar.md)。相对[四分量的真实周期温差](../targetclock/window.md#真实周期磁化率)，这里只控制普通两点，不控制沿途的一访。改动不必来自一张顶点半径表。

## 有限图

取有界度有限图，各边给定两个实数 $0<c_0\le l_e\le u_e\le C_0$。选任一参考各向同性零场键表 $l\le J^0\le u$，以及任一实际各向同性零场键表 $l\le J\le u$。两图均以单实分量磁二点为核 $K^0,K^J$。令
$$
 \begin{gathered}
    \Delta_{ab}=u_{ab}-l_{ab}\quad(a\sim b),\qquad
    \Delta_{ab}=0\quad(a\not\sim b),\qquad v_a=\sum_b\Delta_{ab},\\
       T^0_{xy}=\sum_a v_a E_0[W_x W_a Z_a Z_y] .
 \end{gathered}
$$
$W,Z$ 互异。$T^0$ 与[实际一访](../targetclock/middle.md)仅差固定归一。令 $A$ 为一根轴或两根轴，$B=(W,Z)$ 为两根轴，$|A|=N-2$。把 $A$ 键取 $u$、$B$ 键取 $l$，各自的单实分量二点为 $K_A,K_B$。则逐项有
$$
 \boxed{\begin{aligned}
       K_B&\le K^0,K^J\le K_A ,\\
      |K^J-K^0|&\le K_A-K_B
                    \le C T^0+C K_A \Delta T^0 .
       \end{aligned}}                                               \tag{1}
$$
右端最后一项是普通矩阵乘积。第一行由给定两块平方半径后的条件 Ginibre 或 Griffiths 和表律 FKG。增大 $A$ 键、减小 $B$ 键只会使 $A$ 块半径表增大和 $B$ 块半径表减小。两个各向同性表从各自位置作这两步就到达同一张比较图。

以 $\Pi^B$ 表比较图上单实色单位的 $B$ 路，取 $r_e=\Delta_e/l_e$。定义矩阵
$$
        P_{xy}=\int \sum_{e\ {\rm 沿路}} r_e\,d\Pi^B_{xy}.
$$
步按副本计。每步乘 $1+r_e$ 即改为强色。将乘积减一按选定的步展开，只选一步的贡献为 $P$。至少选两步时，固定最靠近 $y$ 的两枚有序步 $a\to b,c\to d$，在 $x$ 至 $a$ 的所有步上恢复强键，其他段保留弱键。删去所选两步，三段依次用 $X\in A,W,Z$，得
$$
   K_A(x,y)-K_B(x,y)
        =P_{xy}+\sum_{ab,cd}\Delta_{ab}\Delta_{cd}
                   E[X_x X_a W_b W_c Z_d Z_y] .                     \tag{2}
$$
各和按有向邻边。逆操作中每段接法唯一，删边选择数与配对展开阶乘相消，即使选到同一底边两次仍然如此。只删一步同样给
$P_{xy}=\sum_{cd}\Delta_{cd} E[W_x W_c Z_d Z_y]$。

对 $Z_d$ 用[有限费近邻移动](triangle.md#沿路长度的二阶矩)到 $c$，实际比较图的每根色至多两个标号。$W_x W_c Z_c Z_y$ 在给定表后的角均值是非负平衡荷矩的 $1/8$，随 $B$ 块半径和键各自不减。因此 $P_{xy}\le C T^0_{xy}$。在第二项移动后，$X_x X_a$ 随 $A$ 块半径不减，$W_b W_c Z_c Z_y$ 反向，条件独立和 FKG 给
$$
     E[X_x X_a W_b W_c Z_c Z_y]
              \le K_A(x,a) E[W_b W_c Z_c Z_y]
              \le K_A(x,a) E_0[W_b W_c Z_c Z_y].
$$
代回 (2) 得 (1)。

若 $C\Delta T^0$ 的谱半径小于一，立即有
$$
     K_A\le (K^0+C T^0)(I-C\Delta T^0)^{-1},\qquad
     |K^J-K^0|\le
          C(T^0+ K^0\Delta T^0)(I-C\Delta T^0)^{-1}.
                                                                    \tag{3}
$$
逆矩阵用非负级数。即使仅在图的一部分改动，$T^0$ 也只在那部分计价。

## 同温双向窗口

三维偶立方周期，参考表齐次为 $\beta$，$S,L_*$ 为参考磁化率及平均步数。规定每边改动的绝对值至多 $\delta$，不要求同向。可取全部 $l=\beta-\delta,\ u=\beta+\delta$，$v_a=12\delta$。则
$$
 \boxed{\qquad
    \delta\sqrt{S L_*}\le c
       \quad\Longrightarrow\quad
       \max_x\sum_y |K^J(x,y)-K^0(x,y)|
                  \le C S(\delta L_*+\delta^2 S L_*) .
       \qquad}                                                      \tag{4}
$$
实际上 $\max_x\sum_y T^0_{xy}\lesssim\delta S L_*$，由平移后的一处切口与近邻合并，或[初始步数公式](prefix.md#在被动段内再切)。$\Delta$ 行和为 $12\delta$，而 $L_*\lesssim S$，代 (3) 即得。原式允许 $J$ 在各实轴同强的前提下逐边任意改动。

取同样的齐次温差并先送体积。若 $\beta\notin\mathcal D_N$，则 $S,L_*$ 有有限正极限，$\delta\sqrt{S L_*}\le c$ 时整段仍在 $\mathcal D_N$ 外，零场磁化率满足 (4) 对应的上下界。任一可和分支有有限端点 $\beta_0$，则在靠近该端点的可和一侧必有
$$
             S(\beta)L_*(\beta)\gtrsim|\beta-\beta_0|^{-2}.
$$
这里无需在端点假设任意小减弱被动块后有序，也不要求 $\mathcal D_N$ 是一个区间。利用[局部二荷包络](../stream/packet.md#允许两种键强和被动场的外腿估计)在 $\beta_*=\beta_0$ 可用时的 $L_*\lesssim S\Theta(u)$，得到 $S(\beta)\gtrsim |\beta-\beta_0|^{-1}\Theta(2|\beta-\beta_0|)^{-1/2}$。若已有沿段 $|\partial_\beta S|\lesssim S^2\Theta(u)$，积分在同一端点给更强的包络幂，但仍不直接给上述当点 $S L_*$ 形式。
