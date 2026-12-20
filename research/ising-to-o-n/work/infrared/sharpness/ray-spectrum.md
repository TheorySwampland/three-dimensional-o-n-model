# 任意实列的横向与纵向响应谱

## 结论

取整数 $N\ge2$，任意有限零场铁磁单位球面图，非负场列 $u$，实列 $v$ 支撑于 $u>0$。加场 $\sqrt t\,e\cdot S_u$，写 $K_t,L_t$ 分别为横向与纵向协方差矩阵，记号同[割单调性](ray-cut.md)。取
$$
 \begin{aligned}
    F(t)&=K_t[u,v^2/u]-K_t[v],\\
    F_L(t)&=L_t[u,v^2/u]-L_t[v],\\
    G(t)&=(F(t)-F_L(t))/(4t).
 \end{aligned}
$$
在 $u_i=0$ 处 $v_i^2/u_i$ 取零，$G(0)$ 用解析延拓。例如
$$
            F(t)=\sum_{i<j} u_i u_j (K_t)_{ij}
                         (v_i/u_i-v_j/u_j)^2 ,
$$
其中只取 $u_i u_j>0$。下文所说 $k$ 阶 Stieltjes 表示指
$\int_\epsilon^\infty(t+s)^{-k}\,d\mu(s)$，$\epsilon>0$，$\mu$ 为非负测度且 $\int s^{-k}\,d\mu(s)<\infty$。

**定理。** $F$ 有二阶 Stieltjes 表示，并且
$$
               G,\qquad -\tfrac12(3F'+tF'')-G                       \tag{1}
$$
均有四阶 Stieltjes 表示。特别地三个函数都完全单调。更精确地存在共同的非负测度 $\mu,\nu$ 使
$$
  \boxed{\quad
        F(t)=2\int\frac{d\mu(s)}{(s+t)^2},\qquad
        G(t)=6\int\frac{d\nu(s)}{(s+t)^4},\qquad
                        0\le d\nu(s)\le s\,d\mu(s).
       \quad}                                                       \tag{2}
$$
若 $v_i/u_i$ 只取零、一两值，则 $F$ 是 $u$ 的两个互补窗口间的横向核。这个特例的二阶表示已由[原锥上的三元矩阵束](../../dimer-hit/cubic/pencil-angle.md)给出。一般列的场强单调性还可参见[两方向同时平移](../../dimer-hit/cubic/phase-form.md)。本页使用反演两种荷源的根前缀，并在任意阈值处再作一次反演。得到的比较同时控制全部实列和 (1) 的两个谱测度。只由所有割的二阶表示不能直接对任意实列作线性组合，因为平方差一般不满足三角不等式。

## 非负测度的候选

使用[齐次反演](root-prefix.md#齐次反演)的有限标记多项式 $P$ 和[连续参数的根前缀矩阵](ray-cut.md#根的连续参数)。在平移坐标中场已归一为 $\mathbf1$，另一方向 $V$ 任意。先设 $0<s_1<\cdots<s_n$ 是不同根参数，记
$$
 \begin{gathered}
   P(x\mathbf1+\lambda V,\mathbf1+\eta V)
              =2^{-n}\prod_\nu(x+s_\nu(\lambda,\eta)),\\
   b_\nu=\partial_\lambda s_\nu=\sum_i q_{\nu i} V_i,\qquad
   \sigma_\nu=\sum_i q_{\nu i}V_i^2-b_\nu^2,\\
   \begin{pmatrix} A(z)&C(z)\\ C(z)&B(z)\end{pmatrix}
                          =-\sum_{s_\nu<z}\nabla^2 s_\nu\succeq0 .
 \end{gathered}
$$
两变量导数均在零处取。置
$$
 \begin{aligned}
     d\omega(y)&=\sum_\nu \sigma_\nu\,d\delta_{s_\nu}(y)-A(y)\,dy,\\
     \Gamma(z)&=\int (z-y)_+\,d\omega(y),\\
     Q(z)&=\int_{y<z}d\omega(y)+z A(z)-C(z).
 \end{aligned}
$$
由[两轴变换公式 (7)](ray-cut.md#反演后的二阶导数)，
$$
     B(z)=z^2 A(z)+2\int_{y<z} y\,d\omega(y) .
$$
因此
$$
             z Q(z)-\Gamma(z)
                     =\tfrac12[z^2 A(z)+B(z)-2z C(z)]\ge0            \tag{3}
$$
由前缀矩阵半正定成立。这里和下文关于 $z$ 的恒等式只需在 $z>0$ 且不等于任何 $s_\nu$ 时检验。下文关键在于另证 $\Gamma\ge0$。

## 在阈值处再反演

以下只需要 $f(p)=P(p,\mathbf1)$ 的实稳定性、多仿射性、$f(x\mathbf1)$ 次数为 $n$ 及其单根条件。令
$$
                 h(q)=\left(\prod_i q_i\right)
                                f(-z\mathbf1-1/q).
$$
这是实稳定多项式，因为 $q_i\mapsto -z-1/q_i$ 保持开上半平面，且 $f$ 多仿射。$f(-z\mathbf1)\ne0$ 保证 $h(x\mathbf1)$ 次数仍为 $n$。考虑三元齐次式
$$
            y^n h((x\mathbf1+\lambda V)/y)/f(-z\mathbf1).
$$
其 $x^n$ 首项为一，沿 $x$ 方向双曲。确实 $y>0$ 时实根性来自实稳定性，$y<0$ 由取共轭相同，$y=0$ 取极限。故由 [Lewis、Parrilo 与 Ramana 的 Lax 定理](https://arxiv.org/abs/math/0304104)，有实对称矩阵 $W=W(z,V)$ 满足
$$
       h(x\mathbf1+\lambda V)=
          f(-z\mathbf1)\det(x I+\lambda W-D^{-1}),\qquad
                   D=\operatorname{diag}(s_\nu-z).                 \tag{4}
$$
常数矩阵的谱由 $\lambda=0$ 的根 $x=1/(s_\nu-z)$ 决定。不同 $z,V$ 无需使用共同表示。

在 (4) 中取 $\lambda=\epsilon x$，令 $s= z+1/x$。于是新根 $s$ 是
$$
                           z I+D(I+\epsilon W)
$$
的特征值。记从 $s_\nu$ 出发的根为 $\tilde s_\nu(\epsilon)$。在零处对单特征值求二阶导数，
$$
      \tilde s_\nu''(0)=
        2\sum_{\kappa\ne\nu}
           \frac{(s_\nu-z)(s_\kappa-z)|W_{\nu\kappa}|^2}
                          {s_\nu-s_\kappa}.
$$
虽右乘后的矩阵不必对称，零处的矩阵是实对角的。扰动矩阵的两个反向条目相乘给上述分子，可直接微分以第 $\nu$ 坐标为一的特征向量方程。

另一方面，令 $s_\nu(Y)$ 是 $f(x\mathbf1+Y)$ 的根参数，沿 $Y=\lambda V$ 时与 $s_\nu(\lambda,0)$ 相同。由定义，清去 $h$ 的单项式因子后
$$
    \tilde s_\nu
      =s_\nu\!\left((\tilde s_\nu-z)
                [\epsilon V-\epsilon^2 V^2+O(\epsilon^3)]\right),
$$
因为 $-z\mathbf1-(s-z)/(\mathbf1+\epsilon V)$ 等于
$-s\mathbf1+(s-z)[\epsilon V-\epsilon^2 V^2+O(\epsilon^3)]$。由 $\nabla_Y s_\nu=q_{\nu\cdot}$，对比两阶系数得
$$
        \tilde s_\nu'(0)=(s_\nu-z)b_\nu,\qquad
        \tilde s_\nu''(0)=(s_\nu-z)^2\partial_{\lambda\lambda}s_\nu
                                          -2(s_\nu-z)\sigma_\nu.
$$
取 $s_\nu<z$ 的和。第二个表达式按 $\Gamma$ 定义求和给 $2\Gamma(z)$，第一个特征值表达式中同侧成对相消，跨过阈值的每项非负。得到
$$
     \boxed{\quad
      \Gamma(z)=\sum_{s_\nu<z<s_\kappa}
              \frac{(z-s_\nu)(s_\kappa-z)}{s_\kappa-s_\nu}
                              |W_{\nu\kappa}|^2\ge0 .
            \quad}                                                    \tag{5}
$$
特别地 $\Gamma$ 在根区间之外为零，故 $\omega$ 的质量及一阶矩为零。还得到任意凸函数 $\phi$ 的比较
$\int\phi\,d\omega\ge0$，因为分布意义下 $\Gamma''=\omega$。结合 (3)，$Q$ 也是非负且支撑于同一紧区间内的分段常函数。

## 读出两个测度

在高斯平移多项式中只记除去自由高斯的响应，以上标 $\mathrm{pol}$ 表示。由[平移 Hessian](root-prefix.md#还原径向二次型)和根展开，
$$
 \begin{aligned}
      \tfrac12 K_t^{\mathrm{pol}}[V]&=\sum_\nu\frac{b_\nu^2}{t+s_\nu}
                         +\int_0^\infty\frac{C(z)+t A(z)}{(t+z)^2}\,dz,\\
      \tfrac12 K_t^{\mathrm{pol}}[\mathbf1,V^2]&=
                    \sum_\nu\frac{\sigma_\nu+b_\nu^2}{t+s_\nu}.
 \end{aligned}
$$
第二式也由第一式与 $\mathbf1$ 极化得出，因为 $\mathbf1$ 方向上两个前缀对角元均为零。两式相减，用 $t/(t+z)^2=1/(t+z)-z/(t+z)^2$ 后对剩余一阶分母分部求和，得到
$$
     F^{\mathrm{pol}}(t)=2\int_0^\infty\frac{Q(z)}{(t+z)^2}\,dz.
$$
又由[角余项 (9)](ray-cut.md#余项在原图上的形式)所用的恒等式，
$$
    G^{\mathrm{pol}}(t)
           =\int\frac{d\omega(z)}{(z+t)^2}
           =6\int_0^\infty\frac{\Gamma(z)}{(z+t)^4}\,dz .
$$
于是 $\mu,\nu$ 的密度分别为 $Q,\Gamma$，由 (3)、(5) 知其符号与比较。这也直接给出 (1) 中最后一个函数的密度为 $6(z Q-\Gamma)$。

## 通过极限

用[固定半径极限](ray-response.md#取极限与混合项)，先取 $u>0$。在高斯平移坐标归一化后使用 $V=B_*v/(B_*u)$，$B_*=(2L I-J)^{-1}$。上述 $V^2$ 对应的原测试列为 $B_*^{-1}[(B_*v)^2/(B_*u)]$，趋于 $v^2/u$。自由高斯项在 $G$ 中本来就消去，在 $F$ 中对固定场和测试列也是趋于零的常数。重复标记和重根先按固定阶数的单根扰动逼近，再取 $L\to\infty$。若 $u$ 有零坐标，最后令 $u+\epsilon\mathbf1$ 趋于 $u$。

细述测度紧性。上述场配分关于平方场强在复紧集上一致收敛，取偶幂级数即可。固定半径极限沿用独立 Gamma 律的指数矩支配，有限阶扰动只用多项式。每个 $-s_\nu$ 是相应配分的零点，因为完成平方只另乘无零的指数。故沿对角逼近序列，可取共同的 $\epsilon>0$ 使全部根参数不小于 $\epsilon$，只需在原点邻域用归一化配分不为零。以 $s^{-2},s^{-4}$ 分别重权两种测度，所得总质量在 $t=0$ 有界。在 $[\epsilon,\infty]$ 上取弱极限，$s^{-4}d\nu\le s^{-1}(s^{-2}d\mu)$ 仍成立，第二个极限在无穷远没有质量。第一个极限若有无穷远质量，只会给 $F$ 多出非负常数。让 $t\to\infty$ 时球面图中每个有场点都趋于沿 $e$，故 $F(t)\to0$，常数为零。由此得到 (2)。
