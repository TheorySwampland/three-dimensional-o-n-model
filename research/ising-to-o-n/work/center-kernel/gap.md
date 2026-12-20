# 只保留正臂的平移下界

[大位移的同一事件](offset.md)给出两臂合读时每张实层上的平方输运下界。这里给出**只读正臂**的定量结论。它适用于一般有限柱，不需要预先假设中心异常，也不使用自由端对数配分的上界。以下方向指同一个真实柱中从中心向一侧移位，比较的位置都在该侧。

## 一　由条件核的相对熵比较输运

用[端向量](band.md)记号，取偶数 $k=2i$，$1\le i$，$k\le j<L$。记
$$
    X=X_j,\quad Y=X_{j+1},\qquad
    X'=X_{j-k},\quad Y'=X_{j-k+1}.
$$
两对各按原柱相应的联合律，允许任意耦合。给定任意正分解
$$
   T(x,y)=\int F(x,z)G(y,z)\,d\tau(z),\qquad
     K_{x,y}(dz)=F(x,z)G(y,z)d\tau(z)/T(x,y).
$$
有
$$
 \boxed{\qquad
    \mathbb E D(K_{X,Y}\Vert K_{X',Y'})
            \ge k(M_{j,k}-V_0)\ge k(R_i-V_0).
 \qquad}                                                            \tag{1}
$$
$M_{j,k}=k^{-1}p_j\log(a_j/a_{j-k})$，$R_i$ 为前 $i$ 步平均代价，$V_0$ 为中心一步自耦合代价。允许左侧为无穷。层内任意相同正单边因子会在 $K$ 中相消。

**证明。** 设 $P$ 为原柱，$Q$ 为正向延长 $k$ 步的柱，$P'$ 为原柱正向平移 $k$ 步。都在相同坐标 $j,j+1$ 读数。$P,P'$ 在这两层分别给出上述两对边缘。以 $Z$ 表示按 $K$ 加入的中间变量，$c=\log(Z_{2L+k}/Z_{2L})$ 为两份归一配分的对数比。给定 $Z$ 后，其左侧在 $P,Q$ 下有共同条件核，故
$$
     D(P_Z\Vert Q_Z)\ge D(P_{X_j}\Vert Q_{X_j})=k M_{j,k}+c .        \tag{2}
$$
另一方面，$P'$ 与 $Q$ 的右端相同。只在 $P'$ 负侧再延长 $k$ 层就得到 $Q$，两份在这两层的对数比只依赖 $X_j$。在原柱坐标取 $t=j-k\ge0$，有
$$
 \begin{aligned}
    D(P'_{X_j,X_{j+1}}\Vert Q_{X_j,X_{j+1}})
        &=p_t\log(d_t/d_{t+k})+c\\
        &\le p_0\log(\psi/d_k)+c\le kV_0+c .
 \end{aligned}                                                       \tag{3}
$$
中间一步用 $d_{t+k}/d_t=\mathbb E[(d_k/\psi)(X_0)\mid X_t]$ 和 Jensen，末步用[自耦合检验](../center-time/reverse.md#同一对路径的两个相对熵)。

给定两对实层的任意耦合，把 $Z$ 用**第一对**的 $K_{X,Y}$ 生成。其边缘为 $P_Z$。保留第二对与 $Z$，以 $Q_{X_j,X_{j+1}}K_{X_j,X_{j+1}}$ 为参考。先投影到 $Z$ 给出 (2) 的下界，先对第二对取条件后用相对熵的凸性，给出 (3) 加上 (1) 左端的上界。消掉 $c$，再用[位移代价的单调性](shift.md#三偶数步的移动) $M_{j,k}\ge M_{i,k}=R_i$ 即得。

## 二　高斯记录

在单位球面模型中用单层的环境欧氏坐标。对任意可逆矩阵 $C$、$0\le v<1$ 置
$$
        H_\ell=\sqrt\beta(C X_\ell+C^{-\mathsf T}X_{\ell+1}),
   \qquad \omega_{\ell,v}=\operatorname{Law}(H_\ell+\sqrt v\,G),
$$
$G$ 为独立标准高斯。则
$$
    \boxed{\qquad
    W_2^2(\omega_{j,v},\omega_{j-k,v})
             \ge 2(1-v)\, k(M_{j,k}-V_0)
             \ge 2(1-v)\, k(R_i-V_0).
    \qquad}                                                         \tag{4}
$$
事实上 $v=0$ 时直接在 (1) 中用[高斯分解](latent.md#二高斯分解和平方输运)，两份高斯相对熵正好是两个均值平方距离的一半。一般的 $v$ 先在两个柱下都得到方差 $v$ 的记录，(3) 的上界仍由数据处理成立；此后再补方差 $1-v$ 的高斯，所得最终记录仍有 (2)。对先前记录的任意耦合重复证明的最后一步即可。

如果 $C=I$，则对任意耦合，
$$
       \beta\big(\mathbb E|X_j-X_{j-k}|^2+
                  \mathbb E|X_{j+1}-X_{j+1-k}|^2\big)
                        \ge k(R_i-V_0).
$$
这里对应两对相邻层的联合耦合，未把两个单层 Wasserstein 下确界相加。先在任意较长实层窗与其平移之间取一份耦合，再在窗内逐对相加，则
$$
     \boxed{\quad
       W_2^2(\mu_{a:b+1},\mu_{a-k:b+1-k})
                 \ge\frac{(b-a+1) k(R_i-V_0)}{2\beta},
                 \qquad k\le a\le b<L .
     \quad}                                                          \tag{5}
$$
$\mu$ 表示同一柱在所列区间的实层路径边缘。取 $M_{j,k}-V_0$ 替代各位置的 $R_i-V_0$ 也成立。

若某列中心的固定受控插入有非消失的交换差，则由[所有尺度的代价下界](band.md#一结论)，对所有充分大的 $i$ 均有 $R_i-V_0\ge c\log i$。因此 (4)、(5) 在**同一正臂**上分别给出 $c'(1-v) k\log k$ 和 $c'(b-a+1) k\log k$ 的下界。除了插入假设，这些式子不依赖零磁化、三轴对称或横截面与柱长的比例。

## 三　在共同第一张层的条件下

还有一个不同的比较。假设 $i\le j$ 且 $j+k\le L$。改用 $T^k=FG^*$ 的任意正分解，把两段 $X_{j-k}\to X_j$、$X_j\to X_{j+k}$ 分别按同向的 $F,G$ 分解加入 $Z_-,Z_+$。有
$$
 \begin{aligned}
   &D(\operatorname{Law}(X_j,Z_-)\Vert
                          \operatorname{Law}(X_j,Z_+))\\
      &\hspace{12mm}\ge
           kM_{j,k}-p_{j-k}\log(a_j/a_{j-k}) .                       \tag{6}
 \end{aligned}
$$
若 $j\ge k$，则
$$
   \boxed{\quad
          D(\operatorname{Law}(X_j,Z_-)\Vert
                          \operatorname{Law}(X_j,Z_+))
              \ge k(M_{j,k}-V_0)+D(p_{j-k}\Vert p_j).
   \quad}                                                            \tag{7}
$$
这里的 $Z_\pm$ 来自各自跨 $k$ 层的分解，和 (4) 只跨一个实层不同。

**证明。** 用 $g_s=G^*a_s$，令 $h=\log(g_{j+k}/g_j)$。给定 $X_j=x$ 后，$Z_+$ 的密度为 $F(x,z)g_{j+k}(z)/a_j(x)$，第二种密度 $F(x,z)g_j(z)/a_{j-k}(x)$ 也归一。故在 $Z_+$ 下
$$
      \mathbb E\left[
         \left.\exp\left(\log\frac{a_j}{a_{j-k}}(X_j)-h(Z_+)\right)
                            \right|X_j\right]=1 .
$$
在 $Z_-$ 下，给定 $X_{j-k}=u$ 后密度恰为第二种，因而
$$
       \mathbb E[e^{h(Z_-)}\mid X_{j-k}=u]=a_j(u)/a_{j-k}(u).
$$
相对熵变分以第一式的指数内函数作测试，再用第二式及条件 Jensen 即得 (6)。若 $j\ge k$，则
$$
      p_{j-k}\log(a_j/a_{j-k})
          =p_{j-k}\log(d_{j-k}/d_j)-D(p_{j-k}\Vert p_j)
          \le kV_0-D(p_{j-k}\Vert p_j)
$$
如 (3)，即得 (7)。对 $k=1$ 另有[一步似然小增量所迫使的条件反熵](echo.md)，不要求 $M_{j,1}-V_0$ 本身大。
