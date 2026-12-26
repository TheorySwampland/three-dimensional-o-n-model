# 面积阶点荷的逐层局部作用

**研究推导，待复核。** 给[带荷积分的一步](charge.md)准备确定的行和线性项。沿用[固定荷处方](../convex/pole.md)及[小直径多荷的行扣零](../lattice/many.md#一步估计)。这里控制物理边长 $O(L)$ 的盒，允许每个点的荷为 $O(L^2)$，无须在 $L$ 和层数间选取先后顺序。

## 数据

用 GG 的[有界实质量](../convex/negative.md#高层与终点)，
$$
     \epsilon=d5^{-N},\quad a_j=d5^{-j},\quad s_j=a_j/\epsilon,
           \quad g_j=e\sqrt{a_j},\quad \ell_j=-\log g_j .
$$
固定 $L\ge1$。环面足够大且满足原整除条件，允许平移整套五进分块原点。$h\le j\le N$，$h$ 充分大且与 $L,N$ 无关。下文的 $J$ 是预定的充分大固定数，对需要提高的有限批幂先统一预留。$C,c$ 的取值可以变化。取 $R_j=\lceil K_0\ell_j\rceil$，$K_0$ 在 $J$ 后取足够大。

确定最细圆周键和实面满足
$$
     V_N=\exp(i A),\quad F=DA+2\pi *^{-1}\mathfrak s,\quad
           \partial\mathfrak s=q,\qquad f=D^*F ,
$$
$\mathfrak s$ 整数。$q$ 中性，支于固定枚数的点 $x_i$，各荷模至多 $C L^2$。假定以上各表可在同一边长 $C L$ 的物理盒中取紧支，且
$$
 \begin{aligned}
     |F(p)|&\le C\epsilon^2+C\sum_i
                     L^2(1+d_{\rm lat}(p,x_i))^{-2},\\
     \|f\|_\infty&\le C\epsilon^3/L .                              \tag{1}
 \end{aligned}
$$
点距与 $L$ 可比时，[弦势的光滑截断](../convex/pole.md#紧支的确定场)在离连接路径 $cL$ 处过渡即可。确实路径按重数的长度为 $O(L^3/\epsilon)$，故在过渡带，势及其一、二阶差分为 $O(L\epsilon),O(\epsilon^2),O(\epsilon^3/L)$。也允许[近球内只取本点的纯 Coulomb 面](../determinant/local.md#可用的紧支背景)。

## 例外行和确定核

本节固定 $j$，省略尺度下标。$u_x$ 是 $j$ 层位置 $x$ 的 $C_0R$ 格步邻域下方 $s^2\sup |F|$ 截在一，有荷则取一。$C_0$ 可以在若干指定的大常数中变化。取包含支撑及正比于 $L$ 的余量的盒 $\mathcal O$，按 $j$ 层格步计，
$$
 \begin{aligned}
 |\mathcal O|&\le C L^3 g^{-6},\\
 \#\{x:u_x\ge v\}&\le C L^3\ell^3 v^{-3/2}\qquad(0<v\le1),\\
 \sum_x u_x^2&\le C L^3\ell^3 .                                   \tag{2}
 \end{aligned}
$$
第二式在 $v\le C' a^2$ 时由支撑即得。其余位置要么离一枚荷不足 $C R$，要么按 (1) 离一枚荷至多 $C L/\sqrt v$。积分给第三式。令 $D_0$ 为充分大的固定数，内核行取 $u_x\ge\ell^{-D_0}$，其余为正常行。若要求父子两层正常且留出任意固定倍 $R$ 的余地，只须把例外位置扩大到至多 $C L^3\ell^C$ 个。

确定站相位从最细到 $h$ 按[逐块选相位](../lattice/adaptive.md#磁核的统一常数)一次选定，需要平移协变时用[局部选择](../determinant/local.md#局部选相位)。常规块用该处的小曲率条件及原树规范，非常规块按内部最低向量选子块相位。也可在整套计算中统一用[强磁场的树规范](../determinant/pin.md#允许较强磁场的树规范)，因为保留同一常规块规则及统一隙。于是[确定磁核 (1)–(4)](../convex/magnetic.md#跨层极小化)的 $K_{j,A},T_{j,A},M_{j,A}$ 有与 $L,N,j$ 无关的隙和指数核界，且有原 Schur 补。这里隙指一步 $T$ 和加钉细算子。配平单步时只要求当前正常球下方的块都属常规。球内最细实势可沿轴取为 $a_*$，$s\|a_*\|_\infty\le C R u_x$。局部粗角取 $b=\mathcal Q_1^{(s)}a_*$ 并作[树相位配平](../convex/pole.md#确定联络的树规范)，所需的逐级小代表及调树代价均为 $C R u_x$ 以内。若父子同时正常，可令子表的块树为零，父小代表为 $b'=\mathcal Q_1^{(5)}b$，在两层上连接小代表与原确定坐标的站旋转为父站旋转及其块常复制。这些操作在每只球上分别进行。

## 不乘荷数的远尾

用[纯 Maxwell 提升 (4)](../convex/pole.md#自由-maxwell-提升与线性项)，记
$$
 H_j=s_j\mathcal B_j^*D^*D\mathcal B_j,\qquad
 l_j=s_j\mathcal B_j^* f,\qquad
 L_j(B)=g_j^{-2}(l_j,B).
$$
有 $D^*l_j=0$，$|l_j(z)|\le C a_j^3 L^{-1}\exp(-c\,d_j(z,\operatorname{supp}f))$。$\mathcal H_j$ 为[一步树规范极小提升](../convex/patching.md#父表只满足曲率条件的一步)，$E_j$ 为子层自由角提升，$C_j=(E_j^*H_j E_j)^{-1}$。有
$$
       L_j(\mathcal H_j B')=L_{j-1}(B'),\qquad
       r_j=E_j C_j E_j^* l_j,\qquad
                 \|r_j\|_\infty\le C a_j^3/L.                       \tag{3}
$$
首式因 $\mathcal B_j\mathcal H_j$ 和 $\mathcal B_{j-1}$ 只差梯度且 $s_j/g_j^2$ 不变。

在正常球内，把 $b$ 以小表延拓，给使用位置留足 $R$ 的固定倍余量。有
$$
 \begin{aligned}
 (H_j b)(x)&=l_j(x)+O(g^J),\\
 b-\mathcal H_j b'&=r_j+O(g^J),\\
 \sum_{d_j(x,y)\le R}|(K_{j,A}-\mathcal K_j(b))_{xy}|
                        &\le C\ell^C(a_j^3/L+g^J) .                \tag{4}
 \end{aligned}
$$
第二式在父子共同正常并调树后使用。末式的 $\mathcal K_j(b)$ 是用 Maxwell 极小提升及其软钉树相位所得的无质量核，$K_{j,A}$ 也已换到同一局部粗代表。三式均允许增大 $K_0$ 以先取得更高的幂。

**证明。** [原局部提升](../convex/pole.md#自由-maxwell-提升与线性项)与[磁核比较](../convex/magnetic.md#远离核心时的局部核)中直接按每个远块的 $\sum|F|$ 估计会引入 $L^2$。这里在正常球内选 $\chi$，在较小球为一，支在 $a_*$ 的定义域，差分至多 $C/(sR)$，写
$$
 \begin{aligned}
   D^*D(\chi a_*)-f
      &=D^*P+Q,\\
   P&=D(\chi a_*)-\chi F,\qquad Q=D^*(\chi F)-f .
 \end{aligned}
$$
面、键处的 $\chi$ 均按起点取。$P$ 只在过渡带，逐面至多 $C u_x/s^2$。$Q$ 在内区为零，在全格至多 $C(\epsilon^3/L+u_x/s^3)$，因为 $D^*(\chi F)-\chi f$ 的每项含一个 $\chi$ 差分且只读正常球。该分拆避免在含大荷的远处使用 $|F|$。

因此在所读位置，用任意 $i\ge j$，
$$
 \left|s_i\mathcal B_i^*
              (D^*D(\chi a_*)-f)\right|
           \le C\exp(-c5^{i-j}R).
$$
对 $P$ 使用 $D\mathcal B_i$，逐块求和只付 $C s_i^2\|P\|_\infty$，对 $Q$ 使用 $\mathcal B_i$，只付 $C s_i^3\|Q\|_\infty$。同样的界在全格去掉指数后成立。由极小化正交即得 (4) 首式，局部换梯度用 $H_j$ 消梯度及尾界。一步平均为零且树键为零的 $b-\mathcal H_j b'$ 由自由坐标表示，故取 $E_j C_j E_j^*$ 作用于首式得第二式。延拓时可先在子层按整块截断再取父平均。

最后按[磁核证明 (7)](../convex/magnetic.md#远离核心时的局部核)分解 $\chi a_*-\mathcal B_j\mathcal Q_1^{(s)}(\chi a_*)$。其第 $i>j$ 份自由系数在内侧为 $O(a_i^3/L+\exp(-c5^{i-j}R))$，对全部层以 $5^{i-j}$ 加权求和至多 $C(a_j^3/L+g^J)$。全格小表仍由直接配 $D(\chi a_*)$ 的估计保证。用同页带隙逆的截断交换子及小表一阶导数，给末式。外部任意相位只用统一磁隙，因而没有随荷数增长的系数。$\square$

## 有界面系数

可把 $L_j$ 换成紧支真空面读数
$$
        \widehat L_j=(v_j,DB/g_j),\qquad
       \|v_j\|_\infty\le C a_j^2/g_j,\qquad \|v_j\|_2\le C L^{3/2}.
                                                                    \tag{5}
$$
先在 $\mathcal O$ 内留正比于 $L$ 的物理余地，截断 $l_j$。因 $D^*l_j=0$，截断造成的散度总和为零。把每份散度在盒内沿坐标路径连到固定根，作符号相反的修正，得紧支无散 $l_j^c$。由指数尾，
$$
     \|l_j-l_j^c\|_1\le C e^{-cL/a_j},\qquad
                   \|l_j^c\|_\infty\le C a_j^3/L .
$$
多项式损失已用较慢指数吸收。按[闭链扫面](../lattice/lifted.md#紧支修正)在盒内取 $D^*(g_j v_j)=l_j^c$，上确界至多 $C(L/a_j)\|l_j^c\|_\infty$，这给 (5)。在任何上确界按 $L,g_j^{-1}$ 有固定多项式界的实势上，代换误差为 $O(g_j^J)$，允许同时取实际角导数。在最细层若局部真面确为实提升的外差分，就是[紧支平移](../convex/pole.md#紧支的确定场)所需的随机线性项，误差同上。

## 实际采用的行

真空表记作 $Z,U=e^{iB}$。在小球上统一用径向树取 $B$ 的小实代表，随之旋转标量。$\widehat S^0_{j,x}$ 为[原无移除行 (1)](../convex/attach.md#密度与两种读法)，在 $R_j$ 截尾，已去纯 Maxwell 项。记未截断的同一行为 $S^{\rm reg}_{j,x}$。写 $\Omega$ 为把确定粗键换为局部小代表 $b$ 的标量站旋转，按
$$
 \widehat S^A_{j,x}=
 \begin{cases}
 S^{\rm reg}_{j,x}(\Omega Z,B+b)-
                   S^{\rm reg}_{j,x}(0,b), &\text{正常},\\
 \dfrac12\operatorname{Re}\displaystyle\sum_{d_j(x,y)\le R_j}
       \bar Z_x(K_{j,A})_{xy}U(\gamma_{xy})Z_y,&\text{内核}
 \end{cases}                                                        \tag{6}
$$
取带荷行。第一行的两项在同一球作相同延零。这里 $S^{\rm reg}_{j,x}(0,b)=W_{j,x}(0,b)-W_{j,x}(0,0)$。第二行的真空输运取[曲率版路径](../convex/patching.md#局部读数)。确定表在邻域中平坦且取恒等键时，固定 $b=0,\Omega=1$。定义
$$
      \widehat D_j^A=\widehat L_j+
                  \sum_x(\widehat S^A_{j,x}-\widehat S^0_{j,x}).        \tag{7}
$$
每一行对真空站旋转不变。若同一球有另一小代表，(6) 第一行可以改在该代表上计算，读数及定阶导数的误差为 $O(g^J)$，由[逐行换表](../convex/attach.md#密度与两种读法)。若 $|Z|\le C\ell^p$、$|DB|/g\le C\ell^{p'}$，$p,p'$ 为固定非负数，则两种行均有界于 $C(1+\ell^{2p})$。正常行按[小表导数 (7)](../convex/action.md#局部导数与纯角项)从零标量作二次积分，经典标量槽抵消前因子，纯角项本身有界。内核行用指数行和。因而在 $|Z|\le C\ell^2$ 上各行只花 $O(1+\ell^4)$，内核不限制确定磁荷的大小。

在同一份真空小代表 $|B|\le Cg\ell^C$ 上，(6) 各行与确定核二次行之差，在 $Z,B/g$ 坐标下的零阶及各固定正阶导数均为 $O(g\ell^C)$，正阶另有至最远坐标的指数尾。直接用[多荷行比较](../lattice/many.md#一步估计)，其中换核处使用 (4)，零阶小量来自正常行扣除纯角常数。最细层与[真实指数](../convex/pole.md#紧支的确定场)的差至多 $C L^3 g_N\ell_N^C$，因为正常行只剩磁动能的精确改动，内核行缺的裸单点项逐站是 $O(g_N\ell_N^C)$，行数用 (2)。
