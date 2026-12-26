# 完整闭壳两端自由参考下的逐角型位置差商

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设标准柱曲率一致有界。以下取格半径坐标 $Q_b=Q_{\lfloor bR\rfloor}$，右端以整数表示实际格半径。结论不需要磁场极限或分离核的反向绝对连续。

## 两份固定参考

取 $0<\beta<d<w<r<s\le\infty$。在 $Q_s$ 自由态上，$X_x$ 为 $x+Q_\beta$ 的真角表，按平移前的坐标编号。$Y$ 为 $\partial Q_r$ 及更外全部真角，$\pi$ 为其边缘。令 $q$ 为 $Q_d$ 自由图上 $X_0$ 的边缘，$\nu$ 为在当前图再切断 $Q_w$ 出边所得的 $Y$ 边缘。写
$$
       K_x=\frac{dP_{X_x,Y}}{dq\otimes d\pi},
             \qquad v=\frac{d\nu}{d\pi},\qquad
       D_x=\frac{dP_{X_x,Y}}{dq\otimes d\nu}=\frac{K_x}{v}.
$$
$v$ 与 $x$ 无关，$v\ge c>0$ 且 $E_\pi v=1$，由固定比例删边比较成立。允许两侧各读任意私有通道，参考同步推前。以下估计均在 $|x|_\infty\le c_0R$ 上，$c_0$ 只依赖于几何且取充分小，差分所需各位置留在该盒内。

存在 $C<\infty$ 和 $\sigma<\infty$ 使 $m=|\alpha|\ge0$ 时
$$
 \boxed{\begin{aligned}
        \|\Delta^\alpha D_x\|_{L^\infty(q\otimes\nu)}
                   &\le R^{-m} C^{1+m}(m!)^\sigma,\\
        \|\Delta^\alpha K_x\|_{L^2(q\otimes\pi)}
                   &\le R^{-m} C^{1+m}(m!)^\sigma .
 \end{aligned}}                                                      \tag{1}
$$
第一式可在全部有限真角表上取连续密度，故即使整个角型逐点指定也成立。无限外侧只须第一层。第二式保留**真实外部**的边缘，即从 $L^2(q)$ 到 $L^2(\pi)$ 的后验算子的 Hilbert–Schmidt 差商界。未将内侧参考 $q$ 换成真实边缘。

## 只在内端放入任意一阶权

取 $d<d_1<d_2<v_0<w$。先让 $f$ 是 $X_0$ 表空间上的有界函数，$\int|f|\,dq\le1$，不控制其上确界。沿任一轴，取[近似低通](../channel/band.md#有限支撑的近似低通) $g$，参数 $a,l$，$2\le l\le R$，$Ra\ge C_0 l$，$C_0$ 足够大。以 $\mathsf H=1-g$ 表作用在中心格点上的高频差。因 $g$ 的支撑可限在 $c_0 R$ 内，令 $Z=\mathsf H f(X_x)$，有
$$
                   E^{\rm free}_{Q_{d_2}}|Z|\le C .
$$
确实对每个实际平移位置 $y$，在 $y+Q_d$ 切口使其内表恰服从 $q$，对 $X_y$ 的比较仅付常数。$Z$ 支在 $Q_{d_1}$ 内。

对与位移轴相切的固定坐标镜面，在未改全格上将间隙取得足够大。预留固定热时间前，$f(X_x)$ 的反射范数至多为 $C$。因两份镜像各自切出平移的 $Q_d$ 后，绝对值乘积只付 $\|f\|_{L^1(q)}^2$。按[高频乘子与谱锥](../channel/band.md#一个方向的高频)，给定这张镜面的另一侧 $\mathcal H$ 有
$$
                       \|E[Z\mid\mathcal H]\|_2\le C e^{-c l}.
$$
因此[允许一阶内端权的传递 (1)](source.md)给
$$
         E^{\rm free}_{Q_w}|E[Z\mid\partial Q_{v_0}]|
                                        \le C e^{-c l^\kappa}.
$$
再在原图对 $\partial Q_{v_0},Y$ 的联合律删 $Q_w$ 的出边，两端分离。于是对任意有界 $h$，
$$
                   |E[Z h(Y)]|\le
                    C e^{-c l^\kappa}\int |h|\,d\nu .
$$
此处先取共同内核预测的绝对值，再删边。恢复 $\|f\|_{L^1(q)}$ 因子，对两个表的任意矩形同时使用，得
$$
          \|\mathsf H D_x\|_\infty\le C e^{-c l^\kappa}.
                                                                    \tag{2}
$$
取有界 $l$ 或不作滤波时直接由两个切口有 $\|D_x\|_\infty\le C$。

## 留一份真实外部

对每份 $Y$ 有 $\int K_x(z,Y)\,dq(z)=1$，故
$$
   \int |\mathsf H K_x(z,Y)|\,dq(z)\le C,\qquad
   |\mathsf H K_x(z,Y)|\le C v(Y)e^{-c l^\kappa}.
$$
将两式相乘后对 $\pi$ 积分，得
$$
                  \|\mathsf H K_x\|_{L^2(q\otimes\pi)}
                                     \le C e^{-c' l^\kappa}.        \tag{3}
$$
不需要 $v$ 的二阶矩。零阶同样成立。对 (2)、(3) 分别作[逐坐标求和](gevrey.md#逐坐标求和)，取 $p=1$ 得 (1)，例如 $\sigma=2/\kappa$。两侧的私有通道只是在相应积参考的联合空间上作条件平均。

因此对于 $L^2(q)$ 的任意正交规范系 $f_i$，
$$
    \sum_i\left\| E[\Delta^\alpha f_i(X_x)\mid Y]\right\|_2^2
                    \le R^{-2m} C^{2+2m} (m!)^{2\sigma}.
$$
这里的 $q$ 可以取半径为 $R$ 的任一固定较小倍数的自由盒边缘，即使实际内变量只读格半径 $o(R)$ 的区域。只须将读数先看成较大比例真记录的函数。若需同时保留实际小半径的幂，零阶的另一条估计见[小自由盒的平方核](../entropy/envelope.md)。
