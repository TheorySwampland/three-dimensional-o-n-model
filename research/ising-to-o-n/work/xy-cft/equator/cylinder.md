# 在两轴绕满的板上比较有限周期和无限柱

**原格研究推导，待复核。** 三维临界零场自由 XY。设 $N$ 是以格胞计的周期长，用 $i$ 作时间。分子 $P$ 在三轴同周期的立方环面读取。分母 $Q$ 在横向两轴同周期、时间双向无限的柱上读取，用真空平稳律。两份格胞内的原格步数 $s_P,s_Q$ 可不同，各项真角估计一律按本侧原格计算。在时间坐标中间一半内取 $m$ 条板 $I_j$，相邻板间有至少 $10n$ 个空格胞，$D=N/n$，$m\le C D$。各板允许绕满横向两个周期，各自作独立私有报告，得到 $P,Q$ 两份同字母空间的读数。下标 $j$ 表单板边缘，$\otimes$ 表将各板取独立真边缘积。

## 结论

对于任何联合测试 $0\le f\le1$，
$$
 \boxed{\begin{aligned}
       Q_\otimes f
          &\le C\exp\!\left(CmD^2-
               c\sqrt{\min(n,\log(1/Qf))/D}\right),\\
       P f&\le e^{C mD^2+m v} P_\otimes f +m e^{-v}
                                      \qquad(v>0).
 \end{aligned}}                                                     \tag{1}
$$
若 $u\le n$，$u\ge C D^7$，$L=\log(P/Q)$，$L_j=\log(P_j/Q_j)$，则
$$
      \boxed{\qquad
           P\{L>u,\ \max_j L_j\le c_0\sqrt{u/D}/m\}
                         \le C m \exp(-c_1\sqrt{u/D}/m).
            \qquad}                                                \tag{2}
$$
式中只计算指定板组的比值。取 $m=1$ 也成立。两份侧壁都用周期，避免在完整串上出现横向自由边缘。时间有无周期的选择则不同，故不必将一次真空边缘的稀有集直接转给热回返的周期律。

## 横向周期柱的真空

对 $Q$ 取物理周期 $R=N s_Q$，间隙单位 $a=n s_Q$。$T$ 为一原格步的首值归一正转移，$\omega$ 为正单位首向量。则
$$
        \|T^k\|_{\rm HS}\le e^{C D^2}\quad(k\ge a),
   \qquad
        \|T^k-\omega\otimes\omega\|_{\rm HS}
                       \le C e^{-c k/R}\quad(k\ge R).
                                                                    \tag{3}
$$
第一式是[周期长方体热迹](../cofinal/bound.md#压强和热迹)及随 $k$ 的单调性。第二式沿用[热回返的谱隙证明](../operator/return.md#尺度谱隙及自由端投影)。该页的对角上盖
$$
           \operatorname{Tr}T^{2l}
                  \le \exp[2\log(2)(2t_l+t_{2l})]
$$
只用有限横截面上的全对齐、正交钉扎及核的平方公式，逐式适用于横向周期，$t_l$ 为本截面两整端的曲率。长 $l\asymp R$ 时 $t_l\le C$，因为将端面分成固定多片，每片及其固定比例邻域在横向周期图上都能按普通原格取盒，见[周期横截面的分片](../cofinal/charge.md#上界所有荷的概率)。长 $l\ge R$ 时在中途另设整面硬端，让总相位差在各长 $\asymp R$ 的段平分，给 $t_l\le C R/l$。因此有固定 $A$ 使 $\operatorname{Tr}T^{2\lceil A R\rceil}-1\le1/2$。给出真空以外的统一正隙 $c/R$，合第一式即证 (3)。

在每段前后各留 $a$ 步，端点取整，实段长 $l_j\ge a$，间距写成 $e_j+a$，$e_j\ge a$。按[非负张量配对](../rarity/vacuum.md#多段作为一次非负配对)置
$$
 \begin{aligned}
       V_f(z,w)&=\prod_{j=1}^m T^{l_j}(z_j,w_j)
                           E[f\mid(z_j,w_j)_{1\le j\le m}],\\
       G_k(z,w)&=\omega(z_1)
             \prod_{j=1}^{m-1} T^{e_j+k}(w_j,z_{j+1})\,\omega(w_m).
 \end{aligned}
$$
实段内给两端角后独立按本柱桥取样，横向全部角都可读。于是 $Qf=\langle V_f,G_a\rangle$，对 $z_2,\ldots,z_m$ 各作 $T$ 的张量积给出 $G_k=U^kG_0$，两个范数之积至多 $e^{C mD^2}$。同页的[短步分区及长距解析传递 (3)](../rarity/vacuum.md#先将空步一次送到长处)直接以 $Qf$ 开始，故 $k\ge a$ 时有
$$
             \langle V_f,G_k\rangle
              \le C\exp\!\left(CmD^2-
                       c(a/k)\min(a,\log(1/Qf))\right).
$$
由 (3) 同真空乘积的差在 $k\ge R$ 时至多 $C\exp(C mD^2-c k/R)$。取 $k/R$ 为 $\max(1,\sqrt{\min(a,\log(1/Qf))/D})$，舍入后以 $a\ge n$ 即得首式。这一步从未把横向拆成格盒。

## 周期分子

在 $P$ 的环面上取整个横向截面，在每一个空隙中点切断时间方向的穿面键，最末板与第一板之间还可在背面切断。每道切口距所有读数有 $c n s_P$ 的余量。由[分片的删边密度上盖](../screening/wall.md#任意完整角型)所用的[正向删边式 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，每道面用 $O(D^2)$ 片，边长取间距的充分小倍，靠近片的盒均为原格。故
$$
                     P\le e^{C m D^2}\bigotimes_j \pi_j,
$$
其中 $\pi_j$ 是切开后的各自单板边缘。只需在 $P$ 中略去某个 $\pi_j>e^v P_j$ 的部分，按各自的真实边缘合计至多 $m e^{-v}$。其余部分直接用上式，证得 (1) 第二行。这里不能在 $Q$ 的第一行作相同切断后，再任意调换真空与周期单板。

在 (2) 左端的事件上有 $Q$ 质量至多 $e^{-u}$，且 $P_\otimes/Q_\otimes\le\exp(c_0\sqrt{u/D})$。取 $v=c_0\sqrt{u/D}/m$，$c_0$ 足够小。由 $u\ge C D^7$ 及 $m\le C' D$，有 $C''mD^2\le(c/4)\sqrt{u/D}$，(1) 随即给 (2)。对无限字母先以共同测度作有限分箱即可。若取固定格胞数的局部极限，在有限字母上各式直接保留，严格不等号处可将门槛略调小。
