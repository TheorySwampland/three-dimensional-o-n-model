# 末层相位与任意多项式频段

**研究推导，待复核。** 在[稳定连续真空](corridor.md)上固定有限组实光滑紧支向量 $F_j$，模梯度线性无关，$Z_{L,j}=J(F_j(\cdot/L))$。记 $\phi_L(u)=E_0e^{i u\cdot Z_L}$。本页加强[一次反射](interval.md#任意固定频段)的频率范围，不要求先有连续概率密度。

## 结论

存在 $c>0$，对每个固定 $A>1$，充分大 $L$ 后
$$
 \boxed{\begin{aligned}
       0<\phi_L(u)&\le e^{-c L |u|^2},
                               && |u|\le c L ,\\
      0<\phi_L(u)&\le e^{-c_A L^2},
                               && c L\le |u|\le L^A .
 \end{aligned}}                                                     \tag{1}
$$
任意固定点荷表及任意实线性倾斜下，特征函数的模由[Gram 比较](../current/gram.md#同一正型的三个读法)受相同上界控制。$A$ 必须在 $L\to\infty$ 以前指定。

## 选一片随频率改变的端部

第一行由[虚源 (7)](corridor.md#虚方向的任意固定宽度)及 $V_L/L$ 在单位方向上的共同正下界。以下令 $w=|u|$，$F=\sum u_j F_j/w$。这组 $F$ 所有固定阶导数及支撑有共同界，$\|\operatorname{curl}F\|_\infty$ 有共同正下界。选轴 $i$，使
$$
       B_j=\partial_i F_j-\partial_j F_i\qquad(j\ne i)
$$
组成的二分量表其绝对值在某点有共同正下界。本节下标改指 $F$ 的坐标分量。设
$$
        p=L^{3/4}/w,\quad
             L^{3/4-A}\le p\le c^{-1} L^{-1/4},\qquad
                        \eta=1/(64(A+1)).
$$
取 $r$ 使 $\sup_{x_i\ge r}|B(x)|=p$，可用该上确界随 $r$ 的连续性。$r$ 留在固定有界区间内。在这张半空间内以法向积分作规范变换，
$$
        G_i=0,\qquad G_j(x)=\int_{+\infty}^{x_i}B_j(x_\perp,v)\,dv .
$$
如[小端反射](interval.md#任意固定频段)，$G$ 在该半空间是 $F$ 加紧支梯度。记 $H$ 为 $G$ 的普通极向量反射延拓，切向分量作偶延拓。则
$$
          \phi_L(u)^2\le E_0 e^{i w J(H_L)},\qquad H_L=H(\cdot/L).
                                                                    \tag{2}
$$

在闭半空间的所有一、二阶导数满足 $|\nabla^j B|\le C_A p^{1-\eta}$。为证，取 $m>2/\eta$，在任一坐标方向用 $m$ 个等距点，步长 $p^{1/m}$，在法向只向内取点。对阶数 $j$ 的导数用插值多项式或 Taylor 式，误差和点值项分别至多 $C_m p^{(m-j)/m}$ 和 $C_m p\,p^{-j/m}$。混合导数可用指入半空间的有限方向和极化得到。因此
$$
       \|H\|_\infty+\|\nabla H\|_\infty+
             \|\nabla^2 H\|_{\infty,\mathrm{两侧}}
                          \le C_A p^{1-\eta},\qquad
              \int|\operatorname{curl}H|^2\ge c_A p^{2+3\eta}.    \tag{3}
$$
后式因为 $|B|$ 达到 $p$ 的点在本侧半径 $c_A p^\eta$ 的邻域中仍至少 $p/2$，而 $\partial_i G_j=B_j$。即使达到点在镜面上，也至少有半球体积。

## 末层的二次项占优

取 $Y=\mathcal B_0 H_L$ 为[末层帐篷阶梯](corridor.md#平移所有粗格原点)，取 $T$ 为 $H_L$ 以固定物理半径的偶光滑包卷积。由 (3)，
$$
 \begin{split}
   \|P_T(Y-H_L)\|_2^2+\|T-H_L\|_2^2
      +\|\nabla T-\nabla H_L\|_2^2+\|\nabla^2 T\|_2^2
                           \le C_A p^{2-2\eta}.                    \tag{4}
 \end{split}
$$
这里投影 $P_T$ 与平滑表 $T$ 无关。对前两项在镜面固定厚度内直接用 $C_A p^{1-\eta}/L$ 的幅差，共有 $O(L^2)$ 体积。外面用二阶 Taylor，阶梯法向原函数在镜面带内截断，余量为 $O_A(p^{1-\eta}/L^2)$。对后两项在镜面带内用一阶导数上界，带外用两侧二阶导数即可。

由正谱下界，
$$
        \operatorname{Var}J(T)
            \ge \chi\|\operatorname{curl}T\|_2^2
                       -\chi_2\|\nabla\operatorname{curl}T\|_2^2 .
$$
(3)–(4) 将右端从下控制为 $c'_A L p^{2+3\eta}$，因为 $L p^{5\eta}\to\infty$ 一致成立。再用 (4) 的真空方差支配，也有 $\operatorname{Var}J(Y)\ge c''_A L p^{2+3\eta}$。在计算 (4) 和此方差时，$H$ 可以随 $L,w$ 改变。

在 $wY$ 上使用[纯虚末层式 (4)](gas.md#纯虚源只需变化量小)。先送 $M$，末格单步变化至多
$C_A w p^{1-\eta}/L=C_A L^{-1/4}p^{-\eta}=o(1)$，有效站数 $O(L^3)$。故
$$
       \log\phi(wY)\le
            -c'_A L^{5/2}p^{3\eta}+C_A L^2 p^{-4\eta}.
$$
第二项相对第一项至多 $C_A L^{-1/2}p^{-7\eta}=o(1)$。由[平方根界 (3)](corridor.md#虚源的凸函数)及 (4)，将 $\sqrt{-\log\phi(wY)}$ 换成 $\sqrt{-\log\phi(w H_L)}$ 的误差平方至多 $C_A w^2 p^{2-2\eta}$，相对 $L w^2 p^{2+3\eta}$ 也是 $o(1)$。合并 (2)，因 $L^{5/2}p^{3\eta}\ge L^2$，得到 (1)。

本证明只在末级尺度上把高频相位的一段切到小单步变化。未把 $w$ 任意增大而仍维持上述端部的物理直径，所以没有全频可积性结论。
