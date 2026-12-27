# 全部前缀上的后验二点与自选子窗

**研究推导，待复核。** 由[有限图的两个辅助角](../returnpath/phase.md#有限图结论)和[实角曲率](spike.md#两个方向上的结论)，把比较常数取成显式数值，再写成全部格点的总变差形式。取[前缀的秩一方向](../spur/direction.md)的有限零场铁磁球面图列、固定整数 $N\ge2$，非负起窗 $w$ 与终窗 $f$，实色 $X$ 已含实际半径。初图二点 $G$ 满足 $G(f,f)=1,\ G(w,f)>0$，并假设
$$
                 d=1-\langle X_f^4\rangle/3\to0.
$$
按归一的普通桥 $w\to f$ 读真实路径，允许停在实际停留内部。记 $\mathcal H_\tau$ 为前缀资料，$b$ 为终点，$V_\tau,V_*$ 为当前图及读完后的单轴二点。写
$$
 \begin{aligned}
      L_\tau(h)&=\mathbb E[h_b/f_b\mid\mathcal H_\tau],\qquad
       p_\tau(i)=\Pr(b=i\mid\mathcal H_\tau),\\
      B_\tau(h,k)&=\mathbb E[V_*(h,k)\mid\mathcal H_\tau].
 \end{aligned}
$$
条件平均按格点先取，之后可把前缀选的窗放进去。$a_\tau$ 是当前图同窗配分在 $s=t^2/2$ 下首个负根的模倒数，见[一枚首根](../spur/single.md#任意分量只可能漏掉一个首根)。无根时取零。

## 结论

令 $h,k$ 遍历 $0\le h,k\le f$，则
$$
 \boxed{\begin{aligned}
     \sup_{\tau,h,k}
       \big|V_\tau(h,k)-B_\tau(h,k)-a_\tau L_\tau(h)L_\tau(k)\big|
                  &\xrightarrow{\Pr}0 ,\\
     \sup_{\tau,h,k}
       \big(a_\tau L_\tau(h)L_\tau(k)-16 B_\tau(h,k)\big)_+
                  &\xrightarrow{\Pr}0 .
 \end{aligned}}                                                     \tag{1}
$$
两行只要求起端响应严格正。第一行把背景改为末图的条件平均后，允许看前缀再选任意两枚子窗。第二行由[实角曲率](spike.md#两个方向上的结论)给出。特别对单根正腿的所有分拆，取 $k=f$ 即有
$$
     \boxed{\qquad
         \sup_\tau\sum_i
          \big(a_\tau p_\tau(i)-16 f_i B_\tau(i,f)\big)_+
                         \xrightarrow{\Pr}0 .
           \qquad}                                                  \tag{2}
$$

再设存在共同非负包络 $U\ge f,w$，$G(U,U)\le C$，$G(w,f)\ge c>0$，$d(U)=G(U,U)^2-\langle X_U^4\rangle/3\to0$。那么
$$
   \boxed{\begin{aligned}
       \sup_\tau\sum_i
        |f_i V_\tau(i,f)-f_i G(i,f)-a_\tau p_\tau(i)|
                                  &\xrightarrow{\Pr}0 ,\\
       \sup_\tau\sum_i(a_\tau p_\tau(i)-16 f_i G(i,f))_+
                                  &\xrightarrow{\Pr}0 .
   \end{aligned}}                                                   \tag{3}
$$
特别在 $a_\tau\ge\eta>0$ 的一段，可把 $p_\tau$ 的密度上限取为 $16/\eta$，允许去掉总变差趋零的正部。还没有从 (3) 排除非零额外首根。

## 留出空间选子窗

只须在未结束的前缀求证，结束时 $L_\tau(h)=h_b/f_b$，$a_*\le\sqrt{d_*(f)}$。由[任意弱端的末图 (1)](../unmarked/extra/weak.md#结论)及条件极大不等式，
$$
       \sup_\tau\left(
          |B_\tau(f,f)-1|+\mathbb E[d_*(f)\mid\mathcal H_\tau]\right)
                         \xrightarrow{\Pr}0,
     \qquad d_*(f)=V_*(f,f)^2-\langle X_f^4\rangle_*/3 .
                                                                    \tag{4}
$$
另由[单根公式](../spur/single.md#任意分量只可能漏掉一个首根)，$V_\tau(f,f)$ 与 $a_\tau$ 同时一致紧，且 $V_\tau(f,f)-B_\tau(f,f)-a_\tau\to0$ 依概率一致成立。

在每个未读完的前缀，用[两个辅助角 (1)](../returnpath/phase.md#有限图结论)，取 $u=f$，起点为当前活动点，$e=\mathbb E[d_*(f)\mid\mathcal H_\tau]$。得到 (1) 首行，且有显式误差。该文已给第二行的绝对常数版本及 $O_K(e^{1/5})$ 的误差。以下把极限中的系数换成 $16$。

若第二行失败，取满足 (4)、$V_\tau(f,f)$ 及 $a_\tau$ 有界、首行误差趋零的确定性违例序列，允许逐份选择时刻及两枚窗。限制在 $f,h,k$ 这张有限表，取子列使 $V_\tau,B_\tau,L_\tau,a_\tau$ 有极限 $V,B,L,a$。紧性来自各项逐点非负与 $L_\tau(f)=1$。在任意 $cf\le g\le C f$ 上，$c>0$，将当前余桥换到终窗 $g$，密度在 $[c/C,C/c]$ 中。由同一[有限图的方差与交错 (1)–(2)](../returnpath/phase.md#一次变终窗及一侧荷源)，换窗后的末图二点 $V_*(g,g)$ 均值趋于 $B(g,g)$，且末图 $g$ 亏损均值趋零。当前配分的第一倒根趋于 $V(g,g)-B(g,g)=a L(g)^2$，其余倒根的平方和趋零。故在此实开集上，
$$
       \langle e^{X_g}\rangle_\tau\longrightarrow
                       e^{B(g,g)/2}(1+aL(g)^2/2).
$$
将格点权的绝对值放大到固定倍 $f$，用磁矩非负及 $V_\tau(f,f)$ 有界，得全部复系数紧集的一致上界。正规族唯一性给所有实线性组合的同一公式。代入[额外首根界 (2)](spike.md#两个方向上的结论)，排除违例序列。

## 回到整行

在 (1) 取 $k=f$，$h$ 为 $f$ 限制于任意点集。对第二行选正部支撑得 (2)。第一行分别取正负部可得
$$
    \sup_\tau\sum_i
       |f_i V_\tau(i,f)-f_i B_\tau(i,f)-a_\tau p_\tau(i)|
                       \xrightarrow{\Pr}0 .
$$
在共同包络的附加假设下，[旧桥的整行绝对差 (1)](../overlap/margin.md#一条旧桥及终点逐项取模)按 $U$ 的方差恢复单位并除以 $G(w,f)$ 后，给 $\mathbb E\sum_i f_i |V_*(i,f)-G(i,f)|\to0$。先取条件平均再用极大不等式即可把两处 $B_\tau$ 都换成 $G$，得到 (3)。
