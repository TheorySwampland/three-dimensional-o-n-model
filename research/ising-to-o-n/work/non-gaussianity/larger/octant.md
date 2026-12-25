# 一访的两个普通端可同在指定八分体

**研究推导，待复核。** 用[二荷纪录的壳平均 (2)](../twoplane/regular.md#结论)的模型和记号。三维临界最近邻零场铁磁球面，固定 $N\ge2$，$3/2<\rho<3$，$B(s)\le C_0 b_s$。以下不需要 W。令 $D$ 为边长 $s$ 的任意格胞，则有一致的
$$
 \boxed{\qquad
     \sum_{u,v\in D}H_{uv}(x)\asymp s^6g_sb_s
                           \qquad(x\in D).
 \qquad}                                                            \tag{1}
$$
特别允许 $x$ 在角点。下界只需 $u,v$ 同在从 $x$ 出发、朝向胞内的一个八分体，且两位置到 $x$ 及彼此之间距离都介于 $c s$ 和 $s/3$。

## 只向一侧选盒

上界由[一访盒上界 (2)](../twoplane/average.md#结论)和 $X_s\asymp s^3g_s$。由坐标反射和平移，只须在原点的正八分体内证下界。置 $R=\lfloor s/8\rfloor$，则 $B(R)\lesssim b_R$，且 $g_R\asymp g_s,\ b_R\asymp b_s$。取 $0<d\ll\alpha\ll1$，四盒分别记为 $A,B,U,V$，每个半径 $dR$，中心为
$$
       0,\quad R e_1+a,\quad \alpha R e_1+a,\quad (1+\alpha)R e_1+a,
                  \qquad a=4dR(e_2+e_3).
$$
格点取整省略。抽取独立均匀的 $x\in A,y\in B,u\in U,v\in V$，以横线记平均。对每一组，$y-x,u-x,v-x$ 都在正八分体。将下界所要求的位移对之和除以 $R^6g_Rb_R$ 记为 $I$。取距离下界中的 $c>0$ 充分小，故
$$
      \overline{H_{yv}(x)+H_{yu}(x)+H_{uv}(x)}\lesssim I g_R b_R .
$$
这是以 $x$ 为双荷中心的三点平均，每一对位移在相应三个盒的乘积中至多有 $C R^3$ 个原像。

沿用[四盒差](../twoplane/regular.md#只用带标签交换取得四盒差)的 $F_{uv},J_{uv}$。横向平移 $a$ 只改变轴点邻域的比例常数，先取 $\alpha$ 充分小，再取 $d$ 充分小，同一证明给出
$$
          G_{xy}\asymp g_R,\qquad K_{xy}\asymp b_R^2,\qquad
                             F_{vu}-F_{uv}\ge c' g_R^2 .
$$
在六点比较
$$
       |\sqrt{G_{xy}J_{uv}}-\sqrt{K_{xy}F_{uv}}|
                              \le\sqrt{H_{yv}(x)H_{xu}(y)}
$$
中，只对 $x$ 处的因子用上面的平均小量。$y$ 处的因子用[分离多点 (1)](../twoplane/envelope.md#分离多点)的逐点上界 $C g_R b_R$。如四盒差中乘两平方根之和，再交换 $u,v$，由 Cauchy 得
$$
              \overline{J_{vu}-J_{uv}}
                          \ge g_R b_R^2(c''-C\sqrt I).              \tag{2}
$$

## 两处时间分开

取[有序二访 (3)](../../large-charge/orderhit.md#单链的次序恒等式)的 $P_x,\mu_{uv}$，置 $T_A=\sum_{x\in A}P_x,\ T_B=\sum_{y\in B}P_y$，$d\nu=g_R^{-1}\overline{d\mu_{uv}}$，后者只平均普通端。取奇数 $m\ge3$ 满足 $m(3-\rho)>3$，记 $M=R^3 b_R$。由单链一访公式和[分离标记的高矩](../twoplane/regular.md#在同一条普通桥上读两处)，
$$
       \limsup_{\rm vol}\int T_A\,d\nu\lesssim I M,\qquad
       \limsup_{\rm vol}\int(T_A^m+T_B^m)\,d\nu\lesssim M^m.
$$
所用的四盒间距均至少固定倍数 $R$，故高矩证明不变。保留两次访问必须分属不同盒的要求，
$$
 \begin{aligned}
    \overline{|J_{vu}-J_{uv}|}
       &\lesssim \frac{g_R}{R^6}\limsup_{\rm vol}
                                      \int T_A T_B\,d\nu\\
       &\lesssim g_R b_R^2 I^{(m-2)/(m-1)} .
 \end{aligned}
$$
末式用 $T_B$ 的 $m$ 阶和 $T_A$ 在一次与 $m$ 次之间的插值。与 (2) 比较得 $I\gtrsim1$。由于边长 $s$ 的胞从任何点起必有一个八分体容纳上述两位移，这就证明了 (1)。
