# 一个实扭角也能控制周期零模

**研究推导，待复核。** 在任意固定有限 $N\ge2$ 的零场铁磁球面上，非负磁窗按单色方差定标后，向量长度有一致的一个负矩。这只用旋转不变和 Lee–Yang。结合相隔半周期的两张面，把[零模的热迹界](mode.md#周期零模)换成一个平面内的实扭角代价。三、四分量时用不到双盖。

## 任意非负磁窗

在任一有限图上令 $M=\sum_i a_i s_i$，$a_i\ge0$ 且不全为零。按比例缩放使 $\mathbb E (M^1)^2=1$。存在只依赖于 $N$ 的 $\delta>0,C<\infty$ 使
$$
              \boxed{\qquad
                       \mathbb E|M|^{-\delta}\le C .
                     \qquad}                                      \tag{1}
$$
也适用于固定有限窗的零场旋转不变热力学极限，只要取自所述有限图。下面的论证不用密度或小球渐近。

令 $f(t)=\mathbb E e^{\mathrm i t M^1}$，$T\ge1$。先证有固定 $\gamma<1$ 使
$$
            \min_{[T,2T]}|f|\le\gamma\max_{[T,2T]}|f| .               \tag{2}
$$
按[实轴乘积](mode.md#单磁窗的四阶亏损)，$f$ 是多项式 $\prod_j(1-b_j t^2)$ 的紧一致极限，$b_j\ge0$，$\sum b_j\to1/2$。有根时 (2) 显然；否则在该区间上多项式最终无根。其绝对值的对数二阶导数为
$$
        -2\sum_j b_j\frac{1+b_j t^2}{(1-b_j t^2)^2}
            \le -2\sum_j\frac{b_j}{1+b_j t^2}
            \le -c/T^2 .
$$
在中点取严格凹性，两端对数的平均比中点至少小 $c/8$，再取极限即有 (2)。

记 $\Omega$ 是单位球面均匀向量，$G(r)=\mathbb E e^{\mathrm i r\Omega^1}$。由反号对称，$|G(r)-1|\lesssim r^2$，又 $|G(r)|\lesssim_N r^{-1/2}$ 对 $r\ge1$ 成立。后一式直接在第一坐标的密度 $c_N(1-u^2)^{(N-3)/2}$ 上证明。两端长度 $1/r$ 的积分至多 $C_N/\sqrt r$，在余段分部积分，端值与全变差均至多 $C_N\sqrt r$。由旋转不变，$f(t)=\mathbb E G(t|M|)$。

写 $F_j=\Pr(|M|\le2^{-j})$，$p_j=F_j-F_{j+1}$，$j$ 取全体整数。对 $t\in[2^m,2^{m+1}]$，
$$
            |f(t)-F_m|\le C_N\sum_{j\in\mathbb Z}
                                      2^{-|j-m|/2}p_j .
$$
零原子即使存在也被 $F_m$ 完全扣去。于是 (2) 给
$$
                F_m\le C'_N \sum_j 2^{-|j-m|/2}p_j ,
                                      \qquad m\ge0 .                 \tag{3}
$$
取 $1<b\le 2^{1/4}$ 和整数 $l\ge0$，乘 $b^m$，从零加到 $l$。$j<0$ 的总贡献有固定上界，$0\le j\le l$ 的总贡献至多 $C''_N\sum_{j=0}^l b^j p_j$，$j>l$ 的总贡献至多 $C''_N b^l F_{l+1}$，常数在给定的 $b$ 范围内一致。两项一起望远镜，得到
$$
        \sum_{m=0}^l b^m F_m
           \le C''_N\left[1+F_0+
                   (1-b^{-1})\sum_{m=1}^l b^m F_m\right].
$$
取 $b>1$ 足够接近一即可吸收。因此没有零原子，且 $\delta=\log_2 b$ 给 (1)。

## 给定平面内的投影

取任一固定二维正交投影 $P$。可将 $\delta$ 再缩小到 $0<\delta<1$，则
$$
                    \mathbb E|PM|^{-\delta}\le C_N .
$$
只须用长度与均匀方向独立，且 $\mathbb E|\Omega^1|^{-\delta}<\infty$。在 $N>2$ 时无需要求投影恰为全部颜色。

## 周期接缝

在边长 $L$ 的偶周期立方体上取三维最近邻球面，$\beta>0$ 固定。记 $D_\theta(L)$ 为把第一方向某一截面上的跨边作用改为 $\beta s\cdot R_\theta t$ 后，负的对数配分比。$R_\theta$ 在指定二维颜色平面内转动固定角 $\theta\notin2\pi\mathbb Z$，其余颜色不变。用[周期零模](mode.md#周期零模)的 $\chi_L$。有
$$
               \boxed{\qquad
                 \chi_L\le C_{\beta,N,\theta} L^2
                                           \exp(C_N D_\theta(L)).
                          \qquad}                                  \tag{4}
$$
若把 $\theta$ 也保留为参数，右边常数 $C_{\beta,N,\theta}$ 可取 $C_{\beta,N}/\sin^2(\theta/2)$。

令 $U,V$ 为第零面与第 $L/2$ 面自旋，$P_0$ 为其联合律。记 $P_\theta$ 为将第二面全部自旋旋转 $R_\theta$ 后的联合律，$p_0,p_\theta$ 为相对于截面先验的密度。两面联合密度为 $T^{L/2}(u,v)^2/\operatorname{Tr}T^L$，故
$$
                   \int\sqrt{p_0p_\theta}=e^{-D_\theta(L)} .
$$
确实只需把两段正核相乘，旋转在一段的端点出现一次，可沿那一段移动到任意一张接缝。正负扭角有相同配分。$P_\theta$ 是普通两面律的推前，等式不要求它是带缝图上的两面律。

仍以 $M_j$ 表第 $j$ 面磁化向量，$\sigma^2=\mathbb E_{P_0}|M_0|^2\ge N\chi_L/L^3$。以 $A$ 表示
$$
        |M_0-M_{L/2}|\le |M_0-R_{-\theta}M_{L/2}| .
$$
在 $P_0$ 下若 $A$ 不发生，由三角不等式可知
$$
              |\sin(\theta/2)|\,|P M_{L/2}|
                                      \le |M_0-M_{L/2}| .
$$
在 $P_\theta$ 下 $A$ 的概率也由这个事件在 $P_0$ 下的概率上控，将旋转代回即可。用投影负矩及[两面磁化差](mode.md#周期零模)，对任意 $a>0$，
$$
        P_0(A^c)+P_\theta(A)
                 \lesssim_{\beta,N} a^\delta+
                    \frac1{L\sigma^2 a^2\sin^2(\theta/2)} .
$$
在 $A,A^c$ 各自用 Cauchy，亲和度至多为这两个概率平方根之和。取 $a=(L\sigma^2\sin^2(\theta/2))^{-1/(2+\delta)}$ 得
$$
                e^{-D_\theta(L)}
                   \lesssim_{\beta,N}
                   (L\sigma^2\sin^2(\theta/2))^{-\delta/(4+2\delta)} .
$$
这就给出 (4)。此处只控制普通零模，未由实扭角得到所有 $N$ 的[周期压强误差](mode.md#齐次压强)。

## 绕数

在指定旋转平面的有向电流表示中令 $W$ 是穿过这张缝的整数净流，有
$\mathbb E e^{\mathrm i\theta W}=e^{-D_\theta(L)}$。这在任意有限 $N\ge2$ 都可先固定该平面的径向投影及其它坐标，再对余下的 XY 角度展开。故
$$
           \frac{\chi_L}{L^2}\lesssim_{\beta,N}1+\mathbb E W^2,
               \qquad
          \Pr(W=0)\lesssim_{\beta,N}
                (1+\chi_L/L^2)^{-\delta/(4+2\delta)} .
$$
第一项取 $\theta=(1+\mathbb E W^2)^{-1/2}$，用 $\cos x\ge1-x^2/2$ 得配分比至少 $1/2$，再用 (4)。第二项在上一节亲和度的上界中对角度取均匀平均，$\sin(\theta/2)$ 的负幂小于一，可积。
