# 两枚真占时在三阶矩阵中的有序公式

**研究推导，待复核。** 任意有限零场铁磁单位球面，固定有限整数 $N\ge3$，不用 W。取 $z=s^1+\mathrm i s^2$，$\mu_{uv}$ 为[真实普通桥](../traceaxis/active.md#普通链的绝对时间)，两端权为实表 $u,v$，从 $u$ 到 $v$，质量 $\langle z(u)\bar z(v)\rangle$。表有符号时用线性延拓。$T_i$ 为在 $i$ 的实际时间，$T_{i\to j}$ 为在桥上沿给定方向按时序积分的两次实际时间，即
$$
            T_{i\to j}=\int_{s<t}\mathbf1_{\{I_s=i,\, I_t=j\}}\,ds\,dt .
$$
允许 $i=j$，此时为 $T_i^2/2$。本页把有序二访和留下的闭圈同时放入一份[同号端点矩阵](contact.md)的三阶版本。

## 同一批矩阵

固定任意严格正表 $h$，置 $H=\langle |z(h)|^6\rangle$。有随机三阶四元数 Hermite 正半定矩阵 $M_i$，$\sum_i M_i=I$。对任意表 $u$ 及标记 $i$ 写
$$
      U=\sum_k u_k M_k/h_k,\qquad
      X_i=\frac{\operatorname{adj}M_i}{3h_i^2}.
$$
伴随矩阵在可逆处是 $\det M_i\, M_i^{-1}$，其它处用二次多项式延拓。迹一律取实部。对所有 $i,j,u,v$ 同时有
$$
 \boxed{\begin{aligned}
       \langle z(u) z_j^2\,\overline{z(v)z_i^2}\rangle/H
          &=\mathbb E [\operatorname{tr}(X_j U)\operatorname{tr}(X_i V)],\\
       \frac1H\int \langle z_i^2\bar z_j^2\rangle_{1-T}\,d\mu_{uv}
          &=\mathbb E\operatorname{tr}(X_i U X_j V),\\
       \frac4H\int T_{i\to j}\,d\mu_{uv}
          &=\mathbb E[\operatorname{tr}(X_j U)\operatorname{tr}(X_i V)
                              -\operatorname{tr}(X_i U X_j V)] .
 \end{aligned}}                                                       \tag{1}
$$
下标 $1-T$ 是整条桥扣时后的真实平方半径，四根腿另带该处剩余半径。单独的乘积迹按实迹的循环与取共轭不变，对 $i,j$ 交换、$u,v$ 交换都不变。第一行的 $j$ 与 $u$ 配在同一份行列式，故第三行是先经过 $i$ 再经过 $j$。

特别在 $u=v=h$ 时，对任意实系数 $t$ 写 $X=\sum t_i X_i$，
$$
 \boxed{\qquad
    \frac2H\int \Big(\sum_i t_i T_i\Big)^2\,d\mu_{hh}
          =\mathbb E\big[(\operatorname{tr} X)^2-\operatorname{tr}X^2\big].
       \qquad}                                                      \tag{2}
$$
对非负表 $t$，右边逐样本为两倍第二初等对称式；对实表，取期望以后才保证非负。第二行的闭圈项对固定 $i,j$ 是 $u,v$ 的正半定核，对固定非负 $u=v$ 也是 $i,j$ 的正半定核。前者用 $U=V$ 时的平方范数，后者用 $U^{1/2}X_i U^{1/2}$ 的 Gram 阵。

## 单位球面两次插入

先用 $d=3$ 分量的单位球面，记 $\alpha=d/2$，$\gamma=\alpha-1$。对实表 $u,v$ 令
$$
   A=\langle z(u)z(v)\bar z_i^2\rangle,\qquad
   B=\langle z(u)z(v)\bar z_i^2 |z_j|^2\rangle,\qquad
   C_{ij}=\langle z(u) z_j^2\,\overline{z(v)z_i^2}\rangle .
$$
两处插入给
$$
 \begin{aligned}
  B-A/\alpha&=2(1-1/\alpha)\int T_i T_j\,d\mu_{uv},\\
  C_{ij}&=4\int T_{i\to j}\,d\mu_{uv}
                     +\int\langle z_i^2\bar z_j^2\rangle_{1-T}\,d\mu_{uv}.
 \end{aligned}                                                       \tag{3}
$$
用[对称张量切口 (1)](../tensor/cut.md#原格点恒等式)。首行在 $j$ 取平面投影减 $(2/d)I$，在 $i$ 取 $\bar z_i^2$ 的矩阵。前一矩阵在平面上是标量 $1-2/d$，两序同值。两张量同时留在余图给零。次行一正一负，两枚都在开放链时仅从 $u$ 先到 $i$ 的次序非零。只留一枚在余图均为零。

这里补充 $i=j$ 时的计数。仍把两枚标记区分开，各有两条编号腿。沿磁腿追到另一磁腿，经过的标记依次压掉。两枚若落在同一个接合，恢复时按该次序把接合时间 $t$ 拆为三份；积分为 $t^2/2$。两处各有两种腿号，恰消新增的两个 $1/2$。反序给另一个单纯形。分别落在不同接合时用两份独立切口。若两枚不在路径上则完整留下余图矩，包括腿直接在标记之间相接。这样没有对同址的异号腿作约去。

## 如何从同一份矩阵中减掉闭圈

先取 $h=\mathbf1$。用[共同降阶 (1)](../../../../phase-diagram/work/inequality/compress.md#同一压缩关系)的三阶及二阶矩阵律。写 $P=M_i,Q=M_j$，$L=\operatorname{adj}P$，$F=\operatorname{adj}(U,V)$ 是 $\operatorname{adj}$ 的对称双线性极化。按三阶行列式极化，
$$
      C_{ij}=H\,\mathbb E [\operatorname{tr}(X_jU)\operatorname{tr}(X_iV)],
         \qquad
      B=\frac H9 \mathbb E [\operatorname{tr}(L Q)\operatorname{tr}(F Q)].
$$
这时再按点 $j$ 取协方差 $Q$ 的四元数高斯 $w$，每个标准实坐标方差 $1/4$。压到 $w^\perp$ 后，读 $P$ 的二阶行列式再乘 $|w|^2$ 就是 $w^*Lw$，对 $U,V$ 的极化同理。降阶常数为 $9\langle |z(h)|^4\rangle/H$，已把原公式的复腿 $\smash{z/\sqrt2}$ 换回 $z$。因此
$$
 \begin{aligned}
   A&=\frac H9\mathbb E[(w^*Lw)(w^*Fw)]\\
    &=\frac H9\mathbb E[\operatorname{tr}(L Q)\operatorname{tr}(F Q)
                                     +\gamma\operatorname{tr}(L Q F Q)] .
 \end{aligned}
$$
最后一步直接按实坐标作高斯二次型的二阶矩。将两式代入 (3) 第一行，$\gamma=\alpha-1$ 给出
$$
     2\int T_i T_j\,d\mu_{uv}
        =\frac H9\mathbb E[\operatorname{tr}(L Q)\operatorname{tr}(F Q)
                                       -\operatorname{tr}(L Q F Q)] .
                                                                    \tag{4}
$$

三阶的特殊恒等式为
$$
       Q\operatorname{tr}((\operatorname{adj} U)Q)
                       -Q(\operatorname{adj} U)Q
       =U\operatorname{tr}((\operatorname{adj} Q)U)
                       -U(\operatorname{adj} Q)U .
                                                                    \tag{5}
$$
在 $U=I$ 时对角化 $Q$ 即得。一般 $U>0$ 时对 $U^{-1/2} Q U^{-1/2}$ 用此式，两边合同回去再乘 $\det U$。由多项式性即证。把 (5) 对 $U,V$ 极化再与 $L$ 作迹内积，由 (4) 得
$$
       4\int T_i T_j\,d\mu_{uv}
             = C_{ij}+C_{ji}-2H\mathbb E\operatorname{tr}(X_i U X_j V).
$$
由 (3) 的次行，两个次序的闭圈项相同，这就逐个给出 (1)。

## 一般分量及更换总窗

若 $N>3$，先固定前三轴以外的分量，余下三轴半径记为 $a_i>0$。在条件图对三轴单位方向用上述结论，耦合已换为 $a_i a_j J_{ij}$。每条腿的权另乘 $a_i$，$X_i$ 须另乘 $a_i^2$。特别两访多出的 $a_i^2 a_j^2$ 把两次时间都恢复为绝对时间。由[共同底层测度 (1)–(2)](../traceaxis/color.md#一份公共的底层测度)对条件图先读一条三轴桥再平均，就得到原图的真实桥测度，保留全部时序。闭圈项可用原 $N$ 轴的 (3) 次行相减恢复。

具体归一如下。给定条件图，以 $M'_i$ 记三轴单位方向中 $h=\mathbf1$ 的矩阵，$H'$ 为其对应六阶矩。令
$$
      S=\sum_i h_i a_i M'_i,\qquad
      M_i=h_i a_i S^{-1/2} M'_i S^{-1/2}.
$$
在条件变量和矩阵的联合律乘 $H'(\det S)^2/H$，总质量由三阶行列式表示为一。因为
$$
        X_i=\frac{a_i^2}{3\det S}\,S^{1/2}(\operatorname{adj} M'_i) S^{1/2},
$$
(1) 三行在两侧都有所需权。$N=3$ 取 $a_i=1$ 即为单独更换总窗。若要避免条件矩阵律的可测选择，先用有限混合逼近条件图的各个自旋矩和有序二访，后者由 (3) 及反序相减表为有限次矩。取总和为单位阵的矩阵表的弱极限即可。

总窗有零时可把它从上方逼近。只要要求读出的外腿及两枚标记都在总窗严格正的部分，将其余矩阵并成一块后同样可用紧性。若取 $u=v=h$ 且有窗外标记，则可先在每一份严格正总窗上读 (2)，再在左侧传极限，不要求带窗外分母的 $X_i$ 本身紧。
