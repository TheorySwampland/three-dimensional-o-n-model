# 磁化率导数接近速度上界时的零场热涨落

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge2$。在可和点 $\beta$ 写
$$
       s=S(\beta),\qquad w=(1+L)^{-11/6},\qquad
       \theta=\frac{w|S'(\beta)|}{s},
$$
其中 $L$ 是该点的[开迹平均步数参数](../disorder/duration.md)。逆温度在固定正紧区间。由[逐根速度](../disorder/velocity.md)已有 $\theta\le C$。这里给出 $\theta$ 接近常数的一项必要条件，保留温度变化的方向。

## 同一方向上的热涨落

若 $\theta>0$，令 $\sigma=\operatorname{sgn} S'(\beta)$。记零场每点体压强为 $p$，写单侧余项
$$
        Q_\sigma(\beta,r)=p(\beta+\sigma r)-p(\beta)-\sigma r p'(\beta).
$$
有固定 $A,c>0$，只要 $r=A w/\theta\le r_0$，就有
$$
    \boxed{\qquad \frac{Q_\sigma(\beta,r)}{r^2}
                                 \ge c\, s\theta^{12}. \qquad}        \tag{1}
$$
这里 $r_0$ 固定，令扩大的温区仍包含在正温内。有限周期盒上 $Q_\sigma/r^2$ 是 $\beta+\sigma u r$ 处最近邻总能量方差除以体积，按 $(1-u)\,du$ 在 $[0,1]$ 上积分。此积分传入极限只用零场中平移不变态的能量唯一。

取[单侧曲率](level.md#指定一侧的温度曲率) $H_\sigma$。于是
$$
      [\sigma S'(\beta)]_+
              \le C\,\frac{s}{w}\min\{1,(H_\sigma/s)^{1/12}\}.
                                                                    \tag{2}
$$
若 $r>r_0$，则 $\theta\le Cw\le C s^{-1/12}$，末步用 $L\gtrsim s^{9/14}$，也已足够。特别在 $s\to\infty$ 的点列上，若 $|S'|\ge c_0 s^{17/6}$，必须有 $L\asymp s$ 且在同方向上某一 $r\asymp s^{-11/6}$ 处 $Q_\sigma/r^2\gtrsim s$。相比[单侧估计 (4)](level.md#指定一侧的温度曲率)，(2) 在 $H_\sigma$ 与 $s$ 相差很小时仍保留增益。

## 取一个保留导数符号的正场

写 $P_\beta(h)=p(\beta,h)-p(\beta)$，$W_h=2P_\beta(h)/h^2$，$S_h=M_\beta(h)/h$。先证
$$
       \left|S'(\beta)-\partial_\beta W_h\right|
            \le C\,\frac{s}{w}(h/w)^{1/5},\qquad 0<h\le1 .          \tag{3}
$$
在有限偶周期图上，正零点频率为 $\rho_j$，体积为 $V$。对 $\rho$ 求导有
$$
      \left|\frac{d}{d\rho}
        \left(\rho^{-2}-h^{-2}\log(1+h^2/\rho^2)\right)\right|
       =\frac{2h^2}{\rho^3(\rho^2+h^2)}
       \le C\int_0^h\frac{dt}{\rho^2(\rho^2+t^2)} .
$$
末步是 $x^2/(1+x^2)\le C\arctan x$。用[根的有序配对 (1)](../disorder/velocity.md#结论)作温度差商，逐项再乘 $2/V$ 求和，得
$$
   |S'-\partial_\beta W_h|
               \le C\int_0^h (s-S_t)t^{-2}\,dt
               \le C s L^{11/5} h^{1/5}.
$$
重根仍用一致差商上界，不需各根可微。第二步用[场强积分 (3)](../disorder/duration.md#从磁化率下降到平均步数)。右端按 $L^{11/5}\le w^{-6/5}$ 上估，固定可和温度后用[体极限](../disorder/slope.md#体极限)得到 (3)。

令 $h=c_1 w\theta^5$，取 $c_1$ 充分小。(3) 表明
$$
                  \sigma\partial_\beta P_\beta(h)
                            \ge \frac{h^2 s\theta}{4w}.
$$
在 $(\beta,h)$ 处用联合压强支撑面，于 $(\beta+\sigma r,0)$ 读取，得
$$
       Q_\sigma(\beta,r)\ge
                \sigma r\,\partial_\beta P_\beta(h)
                       -[hM_\beta(h)-P_\beta(h)] .
$$
方括号至多为 $s h^2$。取 $A\ge8$ 后右侧至少 $s h^2$，代入 $h,r$ 即得 (1)。

## 发散点处的异常集合

取任意 $0<B<\infty$。考虑 $\beta_0\in\mathcal D_N$ 附近存在可和点列 $\beta_j\to\beta_0$，满足
$$
       |\beta_j-\beta_0|\le B S(\beta_j)^{-11/6}.
$$
则这些 $\beta_0$ 所成集合的 Hausdorff 维数至多 $5/11$。这种距离饱和的情形不必假设导数也大。事实上用[一次跨越 (1)](fold.md#一次跨越)，在 $\beta_0$ 的半径 $r_j=B S(\beta_j)^{-11/6}$ 邻域中，$\mu=p''$ 的质量至少 $c_B r_j^{5/11}$。用[密度异常点的覆盖](budget.md#固定发散点附近)即可。对可数个 $B$ 取并仍有同样结论。这个限制没有排除某个指定温度的异常。
