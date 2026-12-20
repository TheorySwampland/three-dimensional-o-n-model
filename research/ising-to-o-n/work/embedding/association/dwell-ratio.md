# 普通单臂一访概率的局部下界

取三维零场最近邻铁磁 XY 自由态，$\beta_\chi\le\beta\le\beta_m$。沿用[驻留时间](../../xy-threshold/dormant/residence.md)的记号。特别是 $A(x)$ 表示从 $o=0$ 出发的一条普通无限臂访问 $x$ 的概率，$G,K$ 分别为自旋一荷及二荷二点。写
$$
 \begin{gathered}
   r_i=2^i,\qquad a(r)=A(re_1),\quad g(r)=G(re_1),\quad k(r)=K(re_1),\\
   \alpha_i=r_i^{3/2}a(r_i),\qquad
   w_i=r_i^3 k(r_i),\qquad
   M_i=\max_{0\le l\le i}2^{-\lambda(i-l)}\sqrt{w_l},
                              \qquad 0<\lambda<1/2.
 \end{gathered}
$$

## 结论

对任意固定正整数 $m$，有仅依赖温度、$\lambda,m$ 的 $C,p<\infty$，使
$$
 \boxed{\qquad
        \alpha_{i+m}\ \ge\ C^{-1} M_i
             \left(\frac{\max(\alpha_i,\sqrt{w_i})}{M_i}\right)^p .
 \qquad}                                                        \tag{1}
$$
因 $\alpha_i\le C_\lambda M_i$，增大 $p$ 只需调整常数。这个比较允许 $M_i/\sqrt{w_i}$ 无界。特别若 $M_i=2^{o(i)}$，而 $\alpha_i\ge 2^{-o(i)}$ 于一列尺度成立，则向前移动任意固定多个指标仍有同样的指数下界。

## 两个二点下界

令 $\eta$ 为第一色单源振幅律，$T_x$ 是普通单臂在 $x$ 驻留的实际时间，$U_x=\cos(2\theta_x)$。记 $A_x=A(x),\ A_{xy}=A(x-y)$，$K,G$ 类似，$H_{uv}(x)=c(2x-u-v)$。由[驻留时间 (5)](../../xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)，
$$
 \mathbb E T_y=A_y/2,\qquad
       4\mathbb E T_xT_y\ge 4\eta(U_xU_y)-2K_{xy}.
$$
有以下两个方向的界
$$
 \begin{aligned}
 4\mathbb E T_xT_y
     &\ge A_x A_{xy}-\frac{G_x}{G_{xy}} A_{xy}^2
                                -(3+G_x/G_{xy})K_{xy},\\
 4\mathbb E T_xT_y
     &\ge \left(\frac{G_x-G_y}{G_{xy}}-2\right) K_{xy}
                      -A_x A_{xy}-\frac{G_x}{G_{xy}}A_{xy}^2.
 \end{aligned}                                                    \tag{2}
$$
事实上 $4\eta(U_xU_y)\ge a_{o+2y-2x}$，下标为荷表时 $a_P$ 指[一荷远端系数](../../xy-threshold/separation.md)。[六点交换](../../xy-threshold/dormant/hardy.md#保留两壳间的主项)中
$$
       G_{xy}a_{o+2y-2x},\qquad K_{xy}a_{o+y-x},\qquad A_{xy} H_{yo}(x)
$$
三项满足全部三角不等式。确切地说，前两项的差以第三项控制是该页 (7)。反向的第三项至多为前两项之和也用[同一定向中的四端三角式](../../switch/identity.md)，其三组电荷见[二次谐波矩 (4) 的证明](../../xy-threshold/dormant/signal.md#单源振幅的二点核)交换 $x,y$ 后的式子。再用
$$
     G_x-G_y\le a_{o+y-x}\le G_{xy}+G_x,\qquad
     |A_x G_{xy}-G_x A_{xy}|\le H_{yo}(x)\le A_x G_{xy}+G_x A_{xy}
$$
即得 (2)。最后两式见[普通四点比较](../../xy-threshold/dormant/hardy.md#保留两壳间的主项)及[三角式 (3)](three-shell.md#不同根的一次损失)。

以下固定 $R=r_i,\ M=M_i$。在 $|x|\asymp R$ 的任意固定厚壳内，
$$
 A_x+\sqrt{K_x}\lesssim R^{-3/2}M,\qquad
       \left\|Z_E\right\|_3\lesssim M,\qquad
              Z_E=R^{-3/2}\sum_{x\in E}T_x,                          \tag{3}
$$
其中 $E$ 为该厚壳任意子集。第一式由[近腿上界 (2)](../../xy-threshold/dormant/hardy.md#取有足够信号的尺度)、$k$ 单调性及位置比较，第二式是[厚壳三次矩 (6)](../../xy-threshold/dormant/residence.md#厚壳总时间的三次矩)。故若 $E,F$ 各有至少 $cR^3$ 个点，$|y|\ge R'$ 对所有 $y\in F$ 成立，并且 $E\times F$ 上
$\mathbb E T_xT_y\ge \epsilon M^2/R^3$，则
$$
      c^2\epsilon M^2 \le \mathbb E Z_E Z_F
                \le \|Z_E\|_3\|Z_F\|_{3/2}
                \le C M^{3/2}(\mathbb E Z_F)^{1/2},
      \qquad R^{3/2}a(R')\gtrsim\epsilon^2 M .                         \tag{4}
$$
用了 $\mathbb E Z_F\le C R^{3/2}a(R')$。各处的常数允许依赖所选固定厚壳。

## 从二荷下界转移

固定 $0<c_0<1<C_0$。若
$$
              R^{3/2}\sqrt{k(\lfloor c_0 R\rfloor)}\ge\delta M,
                             \qquad 0<\delta\le1,                     \tag{5}
$$
则对某个固定 $p_0$ 有
$$
                      R^{3/2}a(\lceil C_0R\rceil)\gtrsim\delta^{p_0}M.
                                                                         \tag{6}
$$
取 $E=\{2C_0R\le|x|\le3C_0R\}$，$F=\{BC_0R\le |y|\le2BC_0R\}$。固定 $B$ 充分大，可使 $G_x\ge 8 G_{xy}+2G_y$，见[轴向二点的尺度比较](../../continuity/prediction.md#逐点的尺度比较)。由 (3) 在半径 $\lfloor c_0 R/2\rfloor$ 给出的上界及轴向 $k$ 对数凸性，(5) 给
$$
                       K_{xy}\ge c_1\delta^{p_1}M^2/R^3
$$
对所有这些点成立，$c_1>0,\ p_1$ 是固定数。这里用 $K_{xy}\ge k(|x-y|_1)$。若 $a(\lceil C_0R\rceil)^2\ge c_1\delta^{p_1}M^2/(8R^3)$ 已够。否则 (2) 第二行的末两项合计绝对值至多 $(1+G_x/G_{xy})K_{xy}/8$。因此由 $G_x\ge8G_{xy}+2G_y$ 得 $\mathbb E T_xT_y\gtrsim\delta^{p_1} M^2/R^3$，代入 (4) 得 (6)。

## 从一访下界转移

现在只假设 $R^{3/2}a(R)\ge\delta M,\ 0<\delta\le1$，$R$ 可取任意足够大的整数，$M$ 仍取 $M_{\lfloor\log_2 R\rfloor}$。由于尺度只变动固定倍数，(3) 至 (6) 照旧。置 $R'=\lceil 1.05 R\rceil$，取
$$
  E=\{x:|x-0.80R e_1|\le0.01R\},\qquad
  F=\{y:|y-1.10R e_1|\le0.01R\}.
$$
有 $|x|_1\le R$，$|y|\ge R'$，$R/4\le |x-y|\le |x-y|_1\le R/2$。因此 $A_x,A_{xy}\ge a(R)$。

先设 $g(\lfloor 3R/4\rfloor)\le c_2\delta^2 g(\lceil R/2\rceil)$，$c_2$ 充分小。则 $G_x/G_{xy}\le c_2\delta^2$，(2) 第一行的首项至少为 $\delta^2 M^2/R^3$，第二项绝对值由 (3) 控制在首项的四分之一内。若 $k(\lfloor R/4\rfloor)\ge \delta^2 M^2/(32R^3)$，直接用 (6)。否则最后一项也在首项的四分之一内，(4) 给 $R^{3/2}a(R')\gtrsim \delta^4 M$。

余下情形由 $g$ 轴向对数凸性有 $g(R')/g(R)\ge c_3\delta^{p_3}$，其中 $c_3,p_3$ 固定。对 $u=R e_1,\ v=R'e_1$，由[交换三角式 (3)](three-shell.md#不同根的一次损失)，
$$
                a(R')\ \ge\ a(R)\frac{g(R')}{g(R)}
                                      -\frac{H_{uv}(o)}{g(R)} .
$$
过 $x_1=R/2$ 反射，将 $o$ 的二荷与 $u,v$ 分开，得
$$
 H_{uv}(o)^2\le k(R)\, c(u+v-\vartheta u-\vartheta v)
                       \le 2 k(R) g(R)^2 ,
$$
后一步由复 Wick 上界，四个配对距离都不小于 $R$。所以或有 $R^{3/2}a(R')\ge c_3\delta^{1+p_3}M/2$，或有 $R^{3/2}\sqrt{k(R)}\ge c_3\delta^{1+p_3}M/(2\sqrt 2)$。后一情形再用 (6)。

这样以固定幂损失把一访下界从 $R$ 转到 $R'$。重复固定次数即可覆盖 $2^mR$，期间 $M_{\lfloor\log_2 R\rfloor}$ 与起始值相差至多固定倍数。连同 (5)–(6) 便得 (1)，有限个小半径由严格正性并入常数。论证没有假设单源律具备反射正性，用于最后一步反射的只有原真空律。
