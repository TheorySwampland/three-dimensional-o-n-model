# 真实开迹在每根星上的一份严格余量

研究推导，待复核。任意有限铁磁单位球面图，$N\ge2$，$0\le J_{ij}$，同向场 $h_i X_i$，$h_i\ge0$。写 $\mu_h,\mu_0$ 为有场和零场的真实自旋律，$X,Y$ 为两根正交轴，$q_i=X_i^2,\ p_i=Y_i^2$。假设每条正边至少为 $a$，每点的入射强度加本点场至多 $D$，以下 $\delta>0$ 只依赖 $N,a,D$。

在平方表 $q$ 上用强度 $J_{ij}\sqrt{q_i q_j}$ 的符号 Ising。写 $K^h_{ij}(q)$ 和 $m^q_i(h)$ 为它在场 $h_i\sqrt{q_i}$ 下 $X_i X_j,X_i$ 的均值，含端点的实际长度。记
$$
    D_{ij}(q)=K^h_{ij}(q)-K^0_{ij}(q),\qquad M_i=\mu_h X_i.
$$
这里 $D_{ij}\ge0$，可把同向场接到一个共同的自由符号点再用 Griffiths。

## 实场与两枚端点

取[真实不同开迹数](../neutrality/thermal.md#边界密度) $T_i$，即在实场配对展开中经过 $i$ 的不同场路数。则
$$
 \boxed{\quad
   2\mathbb E_h T_i\ \ge\
         h_iM_i+\delta\sum_{j\sim i}h_j M_j+
                  (1+\delta)\sum_{j\sim i}J_{ij}\mu_h D_{ij}(q).
       \quad}                                                       \tag{1}
$$
$\sim$ 只指正边。冻结增量在**有场抽取**的真实表上算。若改为只在零场图上给定两个不同点 $x,y$，令
$$
   G_{xy}=\mu_0(s_x\cdot s_y),\qquad
   c_{i;xy}=\mu_0(X_xX_y-Y_xY_y\mid s_i=e_X),\qquad
   C_{ij,xy}(q)=\partial_{J_{ij}}K^0_{xy}(q).
$$
当 $G_{xy}>0$ 时 $c_{i;xy}/G_{xy}$ 为[一条真实开迹命中 $i$ 的概率](../doubling/share.md#以开迹的不同访问点为权)。有
$$
 \boxed{\quad
       2 c_{i;xy}\ \ge\
           \mathbf1_{\{i=x\text{ 或 }y\}} G_{xy}
            +(1+\delta)N\sum_{j\sim i}J_{ij}\mu_0 C_{ij,xy}(q).
       \quad}                                                       \tag{2}
$$
以上两式可另保留有距离的非负项，见 (4)–(5)。不需要 $N-1$ 维方向满足两键正关联。

## 先固定根作转动

令 $F(q)$ 为光滑实函数。$s_i$ 取定时，$\mu_0(F\mid s_i)$ 只依赖 $q_i$，记为 $P_i(q_i)$。对 $X_iY_i\ne0$，
$$
        P_i'(q_i)
        =\mu_0\left(\left.\sum_j
                 \frac{K^0_{ij}(q) K^0_{ij}(p)}{q_i p_i}
                                  \partial_j F\ \right|\ s_i\right),
                       \qquad \partial_j=\partial_{q_j}.             \tag{3}
$$
事实上同时转动全部自旋，$\dot X_j=Y_j,\ \dot Y_j=-X_j$，这把给定 $s_i$ 的条件律整体送到给定新根的条件律。左边求角导数带因子 $2X_iY_i$。右边先求导，再给定各坐标绝对值。$X,Y$ 两张符号图分别钉住根符号，且条件独立，所以 $X_jY_j$ 的条件均值为 $K^0_{ij}(q)K^0_{ij}(p)/(X_i Y_i)$。这给出 (3)，它也直接说明给定 $q_i$ 的其余平方表关于 $q_i$ 随机递增。此处没有断言全部平方表满足格条件。

取 $F=Z_X(h;q)/Z_X(0;q)$ 为有场和零场的条件符号配分比，写 $L=\log F$。则 $P_i(r)$ 是有场未归一根密度在 $X_i$ 上的偶部，除以零场根密度。按[开迹和偶次系数](../neutrality/thermal.md#边界密度)，第 $t$ 个系数乘先验 $q_i^t$ 的积分再除以 $\mu_0 F$，就是 $T_i=t$ 的概率。因而 $\mu_0(q_iP_i')/(\mu_0 F)=\mathbb E_h T_i$。在 (3) 乘 $2q_i$ 取零场平均，再除以 $\mu_0 F$。$(q,p)$ 的边缘在加场后恰乘上 $F/(\mu_0 F)$，故
$$
 \boxed{\quad
    2\mathbb E_h T_i=
       \mu_h \sum_j
        \frac{K^0_{ij}(q)K^0_{ij}(p)}{p_i q_j}
          \left[h_j m^q_j(h)+\sum_l J_{jl}D_{jl}(q)\right].
      \quad}                                                        \tag{4}
$$
使用了方括号等于 $2q_j\partial_j L$。分母中相应的平方为零时可连续延拓核的商。

改用 $F=K^0_{xy}(q)$，则 $P_i(r)=b_{i;xy}+r c_{i;xy}$，因为给定 $s_i$ 后的两点张量绕此方向不变。$2q_j\partial_j F$ 由[任意位置的导数 (3)](star.md#一处平方长度)给出。故
$$
 \boxed{\quad
   \frac{2 c_{i;xy}}{N}
    =\mu_0\sum_j
       \frac{K^0_{ij}(q)K^0_{ij}(p)}{p_i q_j}
       \left[\mathbf1_{\{j=x\text{ 或 }y\}} K^0_{xy}(q)
                      +\sum_l J_{jl} C_{jl,xy}(q)\right].
     \quad}                                                         \tag{5}
$$
(3) 还给在**任意给定根**后取期望的版本，将 (5) 左端的 $1/N$ 换成 $q_i$ 即可。这里使用的是[转动分部](../resample/rotation.md#二阶式)在根条件下的形式。以两个不同点代替左端重合的两枚标签时，相关未固定根的公式也可由[逐列的转动](../doubling/column.md#没有外场时的核)在一条边处作微分得到。

## 留下相邻的一项

(4)–(5) 右侧每一项都非负，且 $j=i$ 时分式为一。对 $j\sim i$，单边下界给出
$$
         \frac{K^0_{ij}(q)K^0_{ij}(p)}{p_i q_j}
                       \ge (\tanh a)^2 q_i p_j .
$$
在 (4) 的这个 $j$ 处只留 $h_jm^q_j(h)$ 和 $l=i$，在 (5) 只留 $l=i$。下面说明对于留下的各 $W=m^q_j(h),D_{ij}(q),C_{ij,xy}(q)$ 都有
$$
                \mu(q_i p_j W)\ge c\,\mu W,                         \tag{6}
$$
其中 $\mu$ 是相应的真实有场或零场律。

先将 $h$ 视为接到新点 $g$ 的边，取 $q_g=1$。这样 $m^q_j(h)$ 是扩充符号图的 $K_{jg}$，$D_{ij}(q)$ 是沿 $th,\ 0\le t\le1$ 对 $C_{ij,xg}$ 以 $h_x\,dt$ 求和积分。由[平方场比较 (4)](ray.md#应用于端点平方)，固定其余平方后，$C_{ij,uv}(q)/q_i$ 在 $q_i\in[0,1]$ 上最大值至多是最小值的固定倍，关于 $q_j$ 也同样。所需强度界只涉及 $i,j$ 的星，不涉及 $g$ 的星。因此把 $q_i,q_j$ 都移到 $[1/4,1/2]$ 内，新的 $D_{ij}, C_{ij,xy}$ 至少是旧值的正常数倍。$m^q_j(h)$ 用同一比较可先移动 $q_j$，而 $q_i$ 只需增大，因 $K_{jg}$ 关于 $q_i$ 非降。

给定 $i,j$ 外的真实自旋，其余两点的条件律与独立均匀球面一致可比。在这两份先验上，给定 $q_i,q_j$ 后的 $p_j$ 均值是 $(1-q_j)/(N-1)$。对前述两个 $C$ 的读数及其积分，限制 $q_i,q_j$ 即可得到 (6)。对 $m^q_j(h)$ 只限制 $q_j$，再利用独立先验下递增函数与 $q_i$ 正关联即可。至此将相邻项加回对角项，注意 $\mu_0 K^0_{xy}=G_{xy}/N$，得到 (1)–(2)。

## 三维周期的读数

统一正逆温和齐次非负场时，$J_{ij}=\beta$，度六。特别有
$$
  \mathbb E_h T_0\ge (1+\delta) 3\beta\,\mu_h D_{0,e_1}
                                     +(1+6\delta)\tfrac12 h M .
$$
这是[实际热响应的过点项](../neutrality/thermal.md#两个温度条件)与冻结一根符号时的正项之间的**上界方向**，过点项中有严格的一份余量。用 $U^{\rm old}_{ij}$ 表示给定所有坐标平方后原零场点积的条件均值，在有场律下仍按旧条件核读。真实热增量还含
$$
 \mu_h(s_i\cdot s_j)-\mu_0(s_i\cdot s_j)
       =\mu_h D_{ij}+(\mu_h-\mu_0)U^{\rm old}_{ij}.
$$
这里只沿 $X$ 加场，故其它坐标符号的条件核不变。尚未排除后一项抵消前一项，也不能把上述余量直接计作热增益。
