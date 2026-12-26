# 可积二荷纪录与极点尺度的同步

**研究推导，待复核。** 三维最近邻球面模型，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。假设 W。仍用[两端增长](../onset/recurrent.md)的记号
$$
       u_j=\log_2(R^3 b_R),\qquad R=2^j,\qquad
       p=\limsup_j u_j/j,\qquad x=\limsup_R\log_R X_R\le2.
$$
用[磁根前缀和](fan.md)的立方体、正虚根模倒数 $a_{R,k}$、首项 $\chi_R$ 和 $S_R(m)=\sum_{k\le m}a_{R,k}$。引入两个未除磁方差的尺度
$$
        C_R=\left(\sum_k a_{R,k}^4\right)^{1/4},\qquad
        c_j=\log_2 C_R,\qquad z_j=\log_2\chi_R .
$$

## 结论

若
$$
             \limsup_{j\to\infty}\frac{u_j-\tfrac29 c_j}{j}
                      >\frac43,                                    \tag{1}
$$
则有可积二荷纪录 $R\to\infty$ 的子列，沿此列在四阶亏损的极点尺度上，磁根倒数的逐个极限或全为零，或不属于 $\ell^{1+\delta}$，$\delta>0$ 固定。更确切地，以下至少一项成立。

* 可取子列使 $\chi_R/C_R\to0$。
* 可取子列使 $\chi_R/C_R$ 一致有正下界，且某个 $0<\nu<1$ 满足
$$
                  S_R(m)\gtrsim C_R m^\nu
                                      \qquad(1\le m\le R^3).        \tag{2}
$$

若加强假设为
$$
             \limsup_{j\to\infty}\frac{u_j-\tfrac16 z_j}{j}
                    >\frac32 ,                                     \tag{3}
$$
可直接取正二进上密度的可积二荷纪录，同步成为 $\chi_R/R^\Lambda$ 的向下纪录，固定 $\Lambda<3$。在这些尺度上，[前缀下界 (4)](fan.md#立方体中的应用)无须除以 $C_R$ 即成立。

由 $z_j\le c_j\le(3+x)j/2+o(j)$，(1) 的一个充分条件为 $p>5/3+x/9$，特别是 $p>17/9$。同理 (3) 的充分条件包括 $p>23/12$。这里未推出这些上指数条件。对 (1)，即使仅知 $p>3/2$，若在 $u_j/j$ 接近 $p$ 时四阶亏损足够小，也可直接按原式检验。

## 两份增量

用 [Lee–Yang 乘积](../onset/chemical.md#结论)得 $C_R\le(\sum_k a_{R,k}^2)^{1/2}\lesssim(R^3 X_R)^{1/2}$，单点的 $\chi_1>0$。用[铺盒比较 (1)、(2)](fan.md#结论)得
$$
           c_j-c_{j-1}\ge3/4,\qquad z_j-z_{j-1}\ge0.                \tag{4}
$$
固定 $3/2<\ell<2$，置
$$
       H_j=\max_{0\le i\le j}(u_i-\ell i),\qquad h_j=H_j-H_{j-1}.
$$
则
$$
                         0\le h_j\le2-\ell+o(1).                    \tag{5}
$$
事实上 $h_j>0$ 时为真正的二荷纪录，对 $1\le r\le R$ 有
$b_r\le 2^{3-\ell}(R/r)^{3-\ell}b_R$，非二进 $r$ 用轴值不增向下取整即可。若 (5) 失效，在这类纪录上取[磁链共同子列](../tensor/apply.md#结论)，由[零场无余项](vanish.md#全部有限分量在可积二荷纪录上没有余张量)得
$$
       b_{R/2}/b_R\longrightarrow G(e_1/2)\ge2
$$
因为 $G(e_1)=1$ 且 $G$ 是正 Yukawa 混合。因此 $h_j\le u_j-u_{j-1}-\ell\le 2-\ell+o(1)$，矛盾。这里用运行最大值保留 (5)，没有将 $u_j-u_{j-1}\le2+o(1)$ 用到一般尺度。

## 共同的选择

取 $d_j$ 等于 $c_j$ 或 $z_j$，相应取 $\gamma=3/4$ 或 $0$，置
$$
          a=\frac{1/2}{3-\gamma},\qquad
          V_j=H_j-a(d_j-\gamma j).
$$
这里 $d_j$ 只是对数序列。两项假设 (1)、(3) 分别给出
$$
          \limsup_j\frac{u_j-a(d_j-\gamma j)}j>3/2 .
$$
故可将 $\ell$ 取到使 $\limsup V_j/j>0$。记 $\mathcal J$ 为 $V_j$ 严格刷新过去最大值的指标集。由 (4)，每个刷新点都满足 $h_j>0$，而刷新量至多 $h_j\le3-\ell$，故 $\mathcal J$ 有正上密度。

按 (5)，存在 $\Lambda<3$ 和足够大的固定 $j_0$，使对所有 $j\in\mathcal J$、$j_0\le i<j$ 有
$$
          d_j-d_i\le\gamma(j-i)+(H_j-H_i)/a
                                  \le\Lambda(j-i).                  \tag{6}
$$
确实 $\gamma+(2-\ell)/a<3$。稍增 $\Lambda$ 仍取小于三，可使一切充分大的刷新点同时对 $0\le i<j$ 有 (6)，因为需补的早期 $i$ 只有固定多个。取 $d_j=z_j$ 即得 (3) 的结论。

## 从四次幂和读到首段根

在 (1) 下用 $d_j=c_j$。若沿 $\mathcal J$ 有 $\chi_R/C_R\to0$ 的子列，则第一项成立。否则去掉固定多个早期指标后有
$$
                    \chi_{2^i}\ge c\,C_{2^i}
                             \qquad(i\in\mathcal J)
$$
且 (6) 已包含全部过去。以下仍把这个删去早期指标的集合记为 $\mathcal J$。

取 $0<\epsilon<\overline{\operatorname{dens}}(\mathcal J)$，再对
$$
                 \#(\mathcal J\cap[1,j])-\epsilon j
$$
取严格刷新点。这些点也有正上密度，属于 $\mathcal J$，且对每个 $1\le k\le j$，在 $(j-k,j]$ 内至少有 $\epsilon k$ 个 $\mathcal J$ 中的点。因此能取 $0\le l\le k$ 使 $j-l\in\mathcal J$ 且 $l\ge\epsilon k-1$。

应用[铺盒下界 (3)](fan.md#立方体中的应用)读 $8^l$ 个小盒的首根，得
$$
         S_{2^j}(8^k)\ge S_{2^j}(8^l)
            \ge 8^l\chi_{2^{j-l}}
            \gtrsim 2^{(3-\Lambda)l} C_{2^j}
            \gtrsim (8^k)^{\epsilon(1-\Lambda/3)} C_{2^j}.
$$
向下取八进幂即得 (2)。逐个取极限后前缀比较仍成立。按[临界幂的发散 (5)](fan.md#立方体中的应用)，可取 $1+\delta=1/(1-\nu)$。

## 与主窗的衔接

对[主窗](../continuation/weight/apply.md#主窗的收敛)，取单轴方差一，设 $d_R=1-\mathbb E M_R^4/3$，$u_{R,k}=a_k(M_R)d_R^{-1/4}$。由窗权与常数窗的双边比较及[前缀的两侧应用](fan.md#纪录的密度及主窗)，
$$
       \sum_{k\le m}u_{R,k}\asymp S_R(m)/C_R .
$$
这里分母用前缀四次幂和再令长度趋无穷，分子用一次幂和。在 (2) 的情形，[前段根和](root.md#结论)至少为常数倍的 $\log^\nu(1/d_R)$，因 $p_j=2a_j(M_R)^2$ 满足 $\sum p_j^2=d_R$、$p_1\gtrsim (R^3 X_R)^{-1}$，有 $\log(1/d_R)=O(\log R)$。$p_1$ 的下界来自大盒内单点的首根及主窗系数下界。

第一种情形只控制逐枚根，尚不能把越来越长的前段和送到零。第二种情形中的发散也未单独排除 W。
