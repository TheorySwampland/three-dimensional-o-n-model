# 全部前缀上的后验二点与自选子窗

**研究推导，待复核。** 取[前缀的秩一方向](../spur/direction.md)的有限零场铁磁球面图列、固定整数 $N\ge2$，非负起窗 $w$ 与终窗 $f$，实色 $X$ 已含实际半径。初图二点 $G$ 满足 $G(f,f)=1,\ G(w,f)>0$，并假设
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

固定任一满足 (4) 所述误差趋零、上述量有界及最后一个差趋零的确定性样本与时刻列。任意选择两枚子窗 $h,k$，它们可依赖整份当前图。限制在 $f,h,k$ 这张有限表，取子列使 $V_\tau,B_\tau,L_\tau,a_\tau$ 有极限 $V,B,L,a$。紧性来自各项逐点非负与 $L_\tau(f)=1$。以下目标是识别当前图的配分极限，无需事先对所有子窗使用末图二点与初图二点的比较。

## 同号活动腿与末图的条件方差

记 $x$ 为活动点，$z=(X+\mathrm iY)/\sqrt2$。对 $p,q$ 取 $f,h,k$ 的实线性组合，先限于 $cf\le p,q\le C f$，其中 $c>0$。写
$$
 \begin{aligned}
     P(s)&=\langle e^{s z_p+\bar z_q}\rangle_\tau,\qquad
     Q(s)=\frac{\langle z_x e^{s z_p+\bar z_q}\rangle_\tau}
                          {V_\tau(x,q)},\\
     d\mathbb P_\tau^q&=
       \frac{q_b}{f_b L_\tau(q)}\,d\mathbb P(\,\cdot\mid\mathcal H_\tau).
 \end{aligned}
$$
这里 $q$ 只作负源窗。按[活动端拼接 (5)](../overlap/interlace.md#从全部活动腿退回)，
$$
            Q(s)=\mathbb E_\tau^q\langle e^{s z_p+\bar z_q}\rangle_* .
                                                                    \tag{5}
$$
这是有限图恒等式。活动腿只能接负源，经配对路到 $b$，全部余下项按末图计算。实际停留内部先平移已用时间即可。

按[同号导数交错 (3)](../overlap/interlace.md#一边沿正荷源交错)，$P,Q$ 常数项为一，分别有公共指数因子乘负根乘积，降序倒根满足 $\lambda_j\ge\mu_j\ge\lambda_{j+1}\ge0$。特别
$$
 \begin{aligned}
  0\le\sum_j \mu_j^2
      &=Q'(0)^2-Q''(0)\\
      &=\mathbb E_\tau^q\left[V_*(p,q)^2
                         -\tfrac12\langle z_p^2\bar z_q^2\rangle_*\right]
                           -\operatorname{Var}_\tau^q V_*(p,q).     \tag{6}
 \end{aligned}
$$
方括号非负，且由[同窗逐侧放大](../spur/mixed.md#受控子窗)至多为 $C^4 d_*(f)$。换终窗的条件密度在 $[c/C,C/c]$ 中。因此 (4) 给出
$$
          \sum_j\mu_j^2=o(1),\qquad
          Q'(0)=\mathbb E_\tau^q V_*(p,q)=B_\tau(p,q)+o(1).
$$
第二式先由 (6) 得换窗后的方差趋零，再用反向密度有界。这个论证允许在前缀以后选 $p,q$，未对末图上自选窗与初图作比较。

## 配分及额外根

$\sum_{j\ge2}\lambda_j^2\le\sum_j\mu_j^2$，两表尾部一次和相差至多 $\mu_1$，即 $0\le Q'(0)-(P'(0)-\lambda_1)\le\mu_1$。因 $P'(0)=V_\tau(p,q)$，在复紧集上一致有
$$
   \begin{aligned}
      P(s)&\longrightarrow e^{sB(p,q)}(1+s A(p,q)),
                     \qquad A=V-B,\\
      \frac{\langle z_x e^{s z_p+\bar z_q}\rangle_\tau}
                          {V_\tau(x,f)}
             &\longrightarrow L(q)e^{sB(p,q)} .
   \end{aligned}                                                     \tag{7}
$$
这些极限也在 $p,q$ 的全部复系数紧集上一致成立。确实在有界系数集上，可由荷矩非负把源放大到固定倍 $f$。对应同窗配分及单腿式均在 (7) 的已知范围。因此有正规族，由 $p,q$ 各自在 $f$ 附近的实开集确定极限。

按[复源对数导数](../spur/direction.md#复源对数导数)的论证，$A=aL\otimes L$。具体地，在 (7) 置 $s=1,\ p=q=g/\sqrt2$，这给同轴配分及一枚活动实腿的公式。由实 $g$ 的特征函数得 $A(g,g)\ge0$，因为负系数在高斯密度乘二次式时会导致负尾，$B(g,g)=0$ 时由有界性。对 $L(g)=0$，取 $\xi=f+\mathrm i t g$。单轴源的对数导数实部非负，乘回分母模平方再取极限，得
$$
                 1+\tfrac12 A(f,f)-\tfrac12 t^2 A(g,g)\ge0
                                   \quad(t\in\mathbb R).
$$
故 $A$ 消去 $\ker L$，又 $A(f,f)=a$。这证明了 (1) 首行。第二行即对同一候选列使用[额外首根界 (2)](spike.md#两个方向上的结论)。若任一上确界结论失败，可选出同时满足确定性要求的违例样本、前缀及窗，与刚才的论证矛盾。

## 回到整行

在 (1) 取 $k=f$，$h$ 为 $f$ 限制于任意点集。对第二行选正部支撑得 (2)。第一行分别取正负部可得
$$
    \sup_\tau\sum_i
       |f_i V_\tau(i,f)-f_i B_\tau(i,f)-a_\tau p_\tau(i)|
                       \xrightarrow{\Pr}0 .
$$
在共同包络的附加假设下，[旧桥的整行绝对差 (1)](../overlap/margin.md#一条旧桥及终点逐项取模)按 $U$ 的方差恢复单位并除以 $G(w,f)$ 后，给 $\mathbb E\sum_i f_i |V_*(i,f)-G(i,f)|\to0$。先取条件平均再用极大不等式即可把两处 $B_\tau$ 都换成 $G$，得到 (3)。
