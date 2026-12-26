# 开正场后高频净流协方差的严格小量

**研究推导，待复核。** 取三维临界最近邻自由 XY，假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md)一致有界。记 $L_h$ 为齐次非负第一轴场下普通边整数流协方差，Fourier 变换按边中点位移，包含同边接触。以 $H_s=1/\sqrt{s^3X_s}$ 为[盒和单位](helical.md)。$0\le h\le C_* H_s$，$s\ge1$，置
$$
                         \mathcal A_h(k)=\widehat L_h(k)-\widehat L_0(k).
$$
主结论是某个 $\eta>0$ 下，所有 $k\in[-\pi,\pi]^3$ 一致有
$$
        \boxed{\qquad
           0\preceq\mathcal A_h(k)
                \preceq \frac{C}{s}(1+s|k|)^{-\eta} I .
            \qquad}                                                 \tag{1}
$$
在 $|k|\le s^{-1}$ 另有
$$
                \mathcal A_h(k)=\rho(h) I+O(|k|).
                                                                    \tag{2}
$$
因此场对一份波长 $r\ll s$ 的二次型的影响，至多为 $O(r^{-1}(r/s)^{1+\eta})$ 乘普通边表的平方和，指 Fourier 支撑在 $|k|\ge c/r$ 时的上界。此处仅给协方差，不把实净流增压对场的差直接用同一式估计。

## 从触及次数到局部响应

对任意[平滑测试](spray.md)，支在半径 $r$ 盒内、各分量到二阶差分至多 $r^{-1-j}$。在 $r\le c_* s$ 时先证
$$
                    0\le V_h(A)-V_0(A)
                                \le C(r/s)^{1+\eta_0}              \tag{3}
$$
某个 $\eta_0>0$。有限图、任意删边及各点场在 $[0,C_*H_s]$ 的情形也成立。增场单调性给下界。上界用[逐路撤场](../../../ising-to-o-n/work/xy-cft/smoothing/amplify.md#加远场的增量)，闭路的二阶贡献只减，故只需对开路计数测度 $\mu_h$ 积分 $A_\gamma^2$。由[有场小盒触及 (3)](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md#计数触及小盒的开路)，
$$
                   \mu_h\{\gamma\cap Q_r\ne\varnothing\}
                                  \le C(r/s)^{1+2\epsilon}
$$
其中 $\epsilon>0$ 是[小接线严格幂次](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)的增益。这一步在尺度 $s$ 的大盒中看 $r$ 小盒。同时在 $r$ 尺度原场强至多 $C_* H_r$，按[自然强度平滑流](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md)，
$$
        \int(\cosh A_\gamma-1)\,d\mu_h
                              \le E_h e^{A\cdot I}-1\le C .
$$
用 Hölder，二阶积分至多 $C_p(r/s)^{(1+2\epsilon)(1-1/p)}$，取固定充分大的 $p$ 即得。对复表按实虚部分分别使用即可。

## 所有场强共用的高阶频率正则性

用[齐次谱界 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)，
$$
         |L_h(e,f)|\le C (1+D)^{-4},
            \qquad\|\widehat L_h(k)-\widehat L_h(0)\|\le C |k|,
$$
$D$ 为两有向边的中点距。该文证明中的正转移及[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)还给出
$$
         |\nabla_f^\alpha L_h(e,f)|
                           \le C_\alpha(1+D)^{-4-|\alpha|}.          \tag{4}
$$
这里 $\nabla_f$ 只移动第二枚键，不改变方向。具体地，$D$ 大于 $100(1+|\alpha|)$ 时取最大坐标为时间，先让两端各自由传播 $\lfloor D/10\rfloor$ 步。所得向量范数由真实键与镜像的配对各至多 $C D^{-2}$，远距离没有同键接触。中间转移的步数仍至少 $cD$，时间一步差给因子 $1-e^{-E}$，空间一步差给 $1-e^{\mathrm i p_j}$。反向时间步可先扣去 $|\alpha|$ 步。所有因子乘余下传播后至多 $C_\alpha D^{-|\alpha|}$。齐次场对每面反射正性不变，谱锥证明所用[整组移动的解析图](../../../ising-to-o-n/work/ward/flux/chart.md#整组平移的解析延拓)取局部有界词版本，常数不依赖 $h$。小距离直接用有界键及其接触项。由此得 (4)。

对 $k\ne0$、$m\ge2$，有
$$
                   \|\partial_k^\alpha \widehat L_h(k)\|
                     \le C_m |k|^{1-m},\qquad |\alpha|=m .           \tag{5}
$$
按空间半径 $d$ 作光滑二进分解。乘 $m$ 次位移后，每档绝对和至多 $C_m d^{m-1}$，取 $l$ 次位置差分后的绝对和由 (4) 至多 $C_{m,l} d^{m-1-l}$。在 $|k|$ 最大的坐标上求和分部，取 $l=m+2$，每档至多 $C_m d^{m-1}(1+d|k|)^{-m-2}$。求和即得 (5)，在离开零点的闭区上一致。对 $m=1$ 直接将半径 $1/|k|$ 内的项与反演项合并，利用多出的 $O(d|k|)$ 也得到一致常数。反演采用键中点差，两个有向键同时反向，协方差不变。格频率边界附近可用 Fourier 公式继续到相邻周期，非对角项可能变号，半正定性和对角和不变。

## 正算子的频率局部化

增场给 $\mathcal A_h\succeq0$，连续性保证逐频率成立。零频值是 $\rho(h)I$，零场取零，见[齐次角流谱 (4)](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)。由相同线性谱界得 (2)，并有 $\rho(h)\le C/s$。只需处理 $|k|\ge C_1/s$。

取整数 $r\asymp 1/|k|$，小半径取一，选择 $C_1$ 充分大以用 (3)。在第 $j$ 个方向取边表
$$
      A_j(x)=r^{-1} f(x/r)e^{\mathrm i k\cdot(x+e_j/2)},
$$
$f$ 为固定非负非零光滑小盒窗，$f(0)>0$，其余分量为零。它是常数倍的 $r$ 尺度平滑测试，且在 $|p-k|\le c/r$ 有 $|\widehat A_j(p)|\ge c' r^2$。用 (3) 及逐频率正性，各方向求和给
$$
       \int_{|p-k|\le c/r}\operatorname{Tr}\mathcal A_h(p)\,d^3p
                       \le C r^{-4}(r/s)^{1+\eta_0}.               \tag{6}
$$
令 $F(u)=r\operatorname{Tr}\mathcal A_h(k+u/r)$ 于半径 $c$ 的球中，取 $c$ 足够小使球中频率皆与 $|k|$ 同阶。由 (5) 它的任意固定 $m\ge2$ 阶导数一致有界，由 (6) 它非负且 $L^1$ 范数至多 $C(r/s)^{1+\eta_0}$。用单位积分且一至 $m-1$ 阶矩为零的有号光滑紧支核，在原点以半径 $\delta<c$ 取平均，
$$
        F(0)\le C_m\left[\delta^{-3}(r/s)^{1+\eta_0}+\delta^m\right].
$$
这样的核可由不同固定伸缩的同一凸起按 Vandermonde 方程组合。取 $\delta\asymp (r/s)^{(1+\eta_0)/(m+3)}$，再选 $m$ 使 $(1+\eta_0)m/(m+3)>1$。得出 (1)。单独的一阶频率正则性在这里会损失不足以跨过一次幂的指数。

由 (5) 的高阶形式，在同样的小球内对 $F$ 及矩阵各元作导数插值，还可得任意预定有限阶数 $j$ 的
$$
        \|\partial^j\mathcal A_h(k)\|
                  \le C_j |k|^{1-j} (s|k|)^{-1-\eta'}
                        \qquad(s|k|\ge1)
$$
某个 $\eta'>0$。确实用上面的矩核求 $j$ 阶导数，右端改用 $\delta^{-3-j}$ 和 $\delta^{m-j}$，非对角元的绝对值由迹上盖，按最大预定阶数再选 $m$ 即可。
