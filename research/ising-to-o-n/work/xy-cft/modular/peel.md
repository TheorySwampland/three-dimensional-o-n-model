# 不相交的矩形轮廓在原格上的投影

**研究推导，待复核。** 沿用[挖去矩形](excise.md)的假设及记号。即使在整个原格 Hilbert 超积中，有限张没有交点的矩形边界也能逐条消去。与[细环的互信息](../intersect/thin.md)不同，此处测试只需属于复闭空间，算子范数可以随厚度趋于无穷。结论只对在厚度变化中保持不变的向量作出。

## 两面的投影

令 $Q$ 为有界开坐标矩形，$P_G$ 为 $S(G)$ 的正交投影，$p=P_\varnothing$ 为 $\mathcal K_{\rm loc}$ 的投影。若 $Q\Subset V$，$V$ 也是有界开坐标矩形，则
$$
 \begin{split}
   P_Q S(L\cup V^c)&=S(L)\qquad(L\subset Q),\\
   P_{V^c} S(Q\cup L)&=S(L)\qquad(L\subset V^c).
 \end{split}                                                         \tag{1}
$$
这里的 $L$ 不需要与 $Q$ 或 $V$ 的边有正间隔。

先对 $A,B$ 分别支在 $Q,V^c$、$u,w\in\mathcal K_{\rm loc}$ 用[同层乘法](duality.md#全部有限能量)。将中间插入的有限物理能量闭包投影缩至 $p$，只须 $A$ 的单次压缩约化 $\mathcal K_{\rm loc}$，故有
$$
     \langle [B]u,[A]w\rangle=\langle p[B]u,p[A]w\rangle .
$$
得 $P_{V^c}[A]w=p[A]w$，$P_Q[B]u=p[B]u$。等式 (1) 每一行左端的投影都与该行 $L$ 上的列对易，故乘积列情形成立。对任意联合列按[投影 (5)](excise.md#从内侧删去)的同一有限表论证处理。第一行只把右侧真空换成 $w$，第二行的测试是 $[B]u$，其与 $[J]w$ 的系数对 $Q,L$ 上联合收缩 $J$ 作同样的有限和逼近。这里在[内核展开](../action/direct.md#几何与参数)的外部一侧乘入 $B^*$，外部允许无界。反包含由保留 $L$ 明显成立。

## 固定向量的例外集

记 $Q(s)$ 为一族严格嵌套矩形，$s<t$ 时 $Q(s)\Subset Q(t)$。令
$$
 \begin{aligned}
     P_s^-&=\bigvee_{r<s}P_{Q(r)},\qquad
          P_s^+=\bigwedge_{r>s}P_{Q(r)},\\
     R_s^-&=\bigwedge_{r<s}P_{Q(r)^c},\qquad
          R_s^+=\bigvee_{r>s}P_{Q(r)^c}.
 \end{aligned}
$$

对任一**固定**向量 $v$，除了可数多个 $s$，都有
$$
                P_s^-v=P_s^+v,\qquad R_s^-v=R_s^+v .                  \tag{2}
$$
这是两组投影的单调性，各组不同跳跃正交。亦可对固定可分子空间同时选取例外集。整个超积不必可分。

取有限张两两不交的矩形轮廓 $\partial Q_i(s_i)$，每张均按各自的族满足 $v$ 上的 (2)。以 $\Gamma$ 记这些轮廓之并。则
$$
  \boxed{\quad v\in\bigcap_{\epsilon>0}S(\Gamma^\epsilon)
                     \quad\Longrightarrow\quad pv=v .\quad}          \tag{3}
$$
各族假设四边随参数连续，参数为内点。先取一张内部不再含其它轮廓的 $Q(s)$，其余轮廓的充分小固定增厚合称 $L$。对 $r<s$ 有 $P_{Q(r)^c}v=v$，故 $R_s^-v=v$，又由 (2) 得 $R_s^+v=v$。对 $s<t$ 充分接近者，插入 $s<r<t$，于是
$$
         v\in S(Q(r)\cup L),\qquad
         P_{Q(t)^c}v\in S(L)
$$
由 (1) 第二式成立。令 $t\downarrow s$ 即得 $v\in S(L)$。再收窄 $L$，原断言减少一张轮廓。归纳至空集即可。可用的特殊情形包括若干段边各自能补成两两不交的整张矩形轮廓。

同一证明适用于由这些轮廓围出的区域 $I$ 与补部，按穿过每一条边界更换内外约定，则
$$
       v\in S(I)\cap S(I^c)\quad\Longrightarrow\quad pv=v.           \tag{4}
$$
仍从最内的一张开始。换名后设它内部属于 $I$。另一侧给 $R_s^-v=v$，自身给 $v\in S(Q(r)\cup L)$，其中 $L$ 是这一片以外的 $I$，有严格间隔。用 (1) 后得到 $v\in S(L)$，原来另一侧只会扩大，故可归纳。各边界点可归属任一侧。

## 正宽间隔

还可在内外之间先留正隙。设 $A,B$ 处在两种不同颜色的区域中，区域由上述有限张两两不交的矩形轮廓按内外交替涂色得到，且 $A,B$ 都同轮廓保持正距。此时**无例外参数**，有
$$
                         P_A P_B=p.                                 \tag{5}
$$
事实上取最内一张，若 $A$ 在其中，$B$ 在其外，则
$A=A_0\sqcup A_1$，其中 $A_0\subset Q\Subset V$，$A_1,B\subset V^c$。内外名可换。任意 $u\in S(A),w\in S(B)$ 满足
$$
       \langle u,w\rangle=\langle P_{V^c}u,w\rangle,\qquad
       P_{V^c}u\in S(A_1),\qquad pP_{V^c}u=pu .
$$
若某片为空仍可用相同论证。逐次删去最内轮廓即得 (5)。

(5) 使 $A,B$ 上任何两列算子的乘积在 $\mathcal K_{\rm loc}$ 上的压缩可逐因子相乘。若两区域只能以**相交**的几张矩形轮廓隔开，以上消去第一张时未必还有整圈间隔。此处没有给出该情形的乘法。
