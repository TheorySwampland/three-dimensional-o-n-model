# 带荷整数窗的温度总变差

**研究推导，待复核。** 把[真空温度导数](energy.md)扩充到全部普通磁窗，可对每个荷表分别选取任意可测的流事件。关键在先把磁窗内的各表合成一个反射向量，再估计远块。若对每张表分别用反射范数，随后对位置求和，将损失裸点数。

## 结论

冻结自由 Villain 参数 $c\ge c_0>0$，质量 $M=M(c)>0$，$m_-\le RM\le m_+$。$E$ 的端点和 $2j$ 个磁标签均置于 $Q_{CR}$。令 $w$ 为[普通磁权](magnetic.md#盒单位与热导数)，位置在 $Q_{CR}$ 任意重叠。对 $C'=4C+10$ 定义
$$
 \mathcal B_{c,j}(A)=
 \max_{0\le k\le 2j}\ \max_{\sigma_i=\pm1}
   (R^3 X_R)^{-k}
   \sum_{\boldsymbol y\in Q_{C'R}^{2k}}
                    [\textstyle\sum_i\sigma_i y_i;A^2]_c .
$$
这里 $X_R$ 是冻结盒和，$A=A(N|_E)$ 是非负函数，增长至多为某个线性指数，$k=0$ 取真空矩。$F_{\boldsymbol x}$ 是任意每表单独选择的测试，$|F_{\boldsymbol x}|\le A$。在求导时所有权及测试均固定。则
$$
   \boxed{\quad
    \sum_{\boldsymbol x} w(\boldsymbol x)
           \left|\partial_c [q_{\boldsymbol x}; F_{\boldsymbol x}]_c\right|
                      \le C_j M^{-2}\sqrt{\mathcal B_{c,j}(A)} .
           \quad}                                                  \tag{1}
$$
若 $c'\ge c$ 且 $c'-c\le a M^2$，$a>0$ 足够小，则
$$
   \boxed{\quad
       \sum_{\boldsymbol x} w(\boldsymbol x)
       \left\|[q_{\boldsymbol x};N|_E\in\cdot]_{c'}
                 -[q_{\boldsymbol x};N|_E\in\cdot]_c\right\|_{\rm TV}
                             \le C_j(c'-c)M^{-2}.
      \quad}                                                       \tag{2}
$$
总变差用有界单位球的上确界。两份带荷测度仍按各自真空配分归一。

## 近处块的带荷二阶矩

令 $D$ 为任意至多 $C_1 M^{-3}$ 根边的集合，$H_D=\sum_{e\in D}N_e^2$，$Y_D=M^2(H_D-E_c H_D)$。有
$$
     \sum w\,[q;e^{a_0 |Y_D|}]_c\le C_j,\qquad
     \sum w\,[q;Y_D^2]_c\le C'_j .                                \tag{3}
$$
对 $s=\pm a_0 M^2$，先在有限自由图上，带荷指数矩等于真空中心化指数矩乘以把 $D$ 上方差改为 $c/(1-2cs)$ 后的荷比。第一项用[温度块指数矩 (6)](energy.md#温度块的指数矩)。第二项由[冻结矩阵序](bracket.md#冻结矩阵的序)至多为均匀升温到 $b=c+C a_0 M^2$ 的自由全格荷比。取 $a_0$ 足够小，由[磁窗 (2)–(3)](magnetic.md#盒单位与热导数)有共同的带权和上界。送体积即得。故 Cauchy–Schwarz 给
$$
   \sum w\, |[q;F_{\boldsymbol x}Y_D]_c|
                     \le C_j\sqrt{\mathcal B_{c,j}(A)}.           \tag{4}
$$

## 远处块先把标签合起来

若 $D$ 沿某一坐标与 $Q_{CR}$ 相隔 $l\ge3$ 步，则 (4) 右端还可乘以 $C e^{-2M(l-2)}$。具体地，给每份表添加模至多一的复系数 $\epsilon_{\boldsymbol x}$，使 $w\epsilon_{\boldsymbol x}[q;F_{\boldsymbol x}Y_D]_c$ 为非负实数。总荷非零者删去。按[整数流反射内积](../lattice/cosine.md#定理格点反射空间)，在 $Q_{CR}$ 外紧接的半格镜面 $\rho$ 上构造正侧向量
$$
             P=\sum_{\boldsymbol x}w\epsilon_{\boldsymbol x}
                                   (q_{\boldsymbol x},F_{\boldsymbol x}),
$$
选择正侧朝向 $Q_{CR}$。反射时 $\Theta A(N)=A(-\rho_*N)$。于是
$$
 \begin{aligned}
   \|P\|_{\rm OS}^2
        &\le\sum_{\boldsymbol x,\boldsymbol y}w(\boldsymbol x)w(\boldsymbol y)
              [q_{\boldsymbol y}-\rho_*q_{\boldsymbol x};(\Theta A)A]_c\\
        &\le C_j\mathcal B_{c,j}(A).
 \end{aligned}                                                     \tag{5}
$$
第二步用 $2(\Theta A)A\le A^2+(\Theta A)^2$，后项按反射与反号变换回前项。镜面紧贴原盒，合并后的 $4j$ 个标签都在 $Q_{C'R}$，每一表的权至多 $C'_j(R^3 X_R)^{-2j}$。这里反射内积使用的是角权换成 $V_c$ 的版本，其 Fourier 字典由[整数反射空间](energy.md#分离的整数流反射空间)给出。$\|P\|_{\rm OS}$ 控制的是**和**的范数，并不要求 $A$ 对应的角函数逐点有相同的上界。

在 $D$ 一侧用独立紧贴镜面，向量 $(0,Y_D)$ 去真空且范数由真空二阶矩统一上控。两边向量都在旋转不变空间，故由[中性正能隙](../mass/seam.md#角空间的下界)，跨空段的配对获得 $e^{-2M(l-2)}$。与 (5) 合用即为所述加强。坐标方向可随远块选取。

## 对整格求导

每层固定 $E,q,F$ 时有
$$
  2c^2\partial_c[q;F]_c
          =\sum_e\big([q;F N_e^2]_c-[q;F]_c E_c N_e^2\big).         \tag{6}
$$
给出从有限自由图传入的理由。对 $e\notin E$ 固定 $E$ 上的整数表 $n$，删去 $E$，余图荷为 $q-\partial n$。用删边图自身的真空能量作减项后，余图带荷差由[局部能量插入 (3)](energy.md#删边后的混合导数)的粗版支配。其余真空能量差 $E_{-E}N_e^2-E_c N_e^2$ 则用同一展开取 $F=1,q=0$ 求回。由高斯尾支付关于 $|q|_1+2|n|_1$ 的阶乘，在参数紧邻域有常数依赖固定 $E,q,F$ 的求和支配，且局部读数连续。于是先在紧子区间积分再送体积即可得 (6)。这一步仅用于固定窗口的恒等式。

以格距 $\lceil1/M\rceil$ 为边长划分整格块，按起点划边。将 (6) 按块求和，对接触 $Q_{CR}$ 及紧靠原盒的块用 (4)，其余用远块加强。距离第 $n$ 层的块数至多 $C(1+n)^2$，故总计为 $C_j M^{-2}\sqrt{\mathcal B_{c,j}(A)}$。得证 (1)。取 $A=1$ 时各温度下右端的 $\mathcal B$ 一致有界，盒和与质量沿所给短区间可比，积分后选取各表的最优测试得到 (2)。

如果 $A=e^{(t,N)}$ 或 $A=|(t,N)|^p$，则沿有序温度段 $[c,b]$，$\mathcal B_{c',j}(A)$ 可由上端 $b$ 处的样本上控。前者用[实母函数的矩阵序](bracket.md#冻结矩阵的序)，后者用[任意阶矩的和差估计](moment.md#任意两份有和差正性的律)。这说明为什么只给上端的一组带荷流矩即可处理整段温度。
