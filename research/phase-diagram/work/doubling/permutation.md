# 立方周期的逐圈整除律与接缝压强

研究推导，待复核。取[固定长宽比的两层亲和度](affinity.md)的三维零场有序点、偶宽 $L$、时间周期 $l=rL$，$r\ge1$ 为固定整数，允许 $r=1$。取 $N\ge2$，$d=(N-1)/2$，$c_N,B_r,\rho$ 同该文。记 $Z$ 为普通配分，$\lambda$ 为单步首值，$\mathcal A$ 为[无色圈的每个时间绕数均被 $N$ 整除](twist.md)。以下与[时间远长于宽度乘对数的结果](twist.md#结论)使用不同的极限。

## 真实周期

有
$$
 \boxed{\begin{aligned}
       \mathbb P(\mathcal A)
          &\sim \frac{2c_N}{N}
                  \left(\frac r{\rho L}\right)^d
                            \exp\!\left(\frac{B_{Nr}-N B_r}{2}\right),\\
       Z\,\mathbb P(\mathcal A)/\lambda^{rL}
          &\longrightarrow\frac2N
                            \exp\!\left(\frac{B_{Nr}-B_r}{2}\right)<1 .
 \end{aligned}}                                                       \tag{1}
$$
第二行对 $N=2$ 亦严格小于一，因为 $B_r$ 严格递减。令 $K$ 为全图边副本数。任意两个有序温度 $\alpha,\gamma$，即使其间经过无序温度，
$$
   \boxed{\quad
     \lim_{L\to\infty}\int_\alpha^\gamma
           [\mathbb E(K\mid\mathcal A)-\mathbb E K]\,\frac{d\beta}{\beta}
                   =d\log(\rho_\alpha/\rho_\gamma).
     \quad}                                                         \tag{2}
$$
因此若有序分支存在有限右端，只在真实立方体上，这个逐圈整除的正超额积分已经必须无界。这里未得到上界或逐温度的导数等式。

## 一般固定接缝

设 $g\in O(N)$ 固定，不动空间 $F$ 的维数 $h\ge1$，在其正交补上的限制为 $g_0$，$b=N-h$。在时间接缝上作 $g$ 和横向平移 $y_L$，$y_L/L\to y\in\mathbb R^2/\mathbb Z^2$，记配分为 $Z_{g,y_L}$。令 $\omega_k=2\pi|k|$，
$$
            \mathcal B_r(Q,y)=\prod_{k\in\mathbb Z^2\setminus\{0\}}
                   \det(I-e^{-r\omega_k}e^{2\pi\mathrm i k\cdot y}Q)^{-1}
$$
用于任意有限维实正交矩阵 $Q$。空维取一，整个乘积按 $k,-k$ 合并后为正实数。令 $G=I_{h-1}\oplus g_0$，$c_h=2^{(h-3)/2}\Gamma(h/2)/\sqrt\pi$。则
$$
 \boxed{\quad
       \frac{Z_{g,y_L}}{\lambda^{rL}}
          \sim \frac{1}{c_h\,|\det(I-g_0)|}
                    \left(\frac{\rho L}r\right)^{(h-1)/2}
                         \mathcal B_r(G,y) .
     \quad}                                                         \tag{3}
$$
若 $h=0$，则 $Z_{g,y_L}/Z\le C_r e^{-c_{g,r}L}$。特别地，只有光滑转角的固定部分给出 $L$ 的正幂。$g=I,y=0$ 时 (3) 回到[普通周期的压强](shape.md#结论)。

## 方向积分

由[亲和度公式 (2)–(3)](affinity.md#结论)，$Z_{g,y_L}/Z$ 等于 $I_{r,L}(n,g\tau_{y_L})$ 对均匀单位方向 $n$ 的积分。若 $h=0$，$|gn-n|$ 一致离零即得指数小。若 $b=0$，不必对方向局部化，直接应用该公式即可。设 $h,b\ge1$。把 $n$ 在 $F^\perp$ 的投影写成 $v$，它在单位球内的密度为
$$
       \frac{\Gamma(N/2)}{\pi^{b/2}\Gamma(h/2)}
                      (1-|v|^2)^{h/2-1}.
$$
给定 $v$ 后其余方向是 $F$ 内均匀球面方向 $e$，$h=1$ 时为两点等概率。$|gn-n|=|(g_0-I)v|$ 与 $|v|$ 一致可比。$|v|\ge1/2$ 的贡献指数小。在余下区域令 $v=w/\sqrt L$，用趋于恒等的转动将 $n$ 送回 $e$。共轭后的内部变换在 $e^\perp$ 上极限为 $G$，对 $e$ 的位移乘 $\sqrt L$ 后趋于 $(g_0-I)w$。因而由 (2) 的指数上界作支配收敛，
$$
    \lim_L L^{b/2}\frac{Z_{g,y_L}}{Z}
        =\frac{\Gamma(N/2)}{\Gamma(h/2)}\,
               \frac{(2r/\rho)^{b/2}}{|\det(I-g_0)|}
                     e^{-dB_r}\mathcal B_r(G,y).
$$
乘普通热迹即得 (3)。除去幂次的前因子中，$2^{b/2}\Gamma(N/2)/(\Gamma(h/2)c_N)=1/c_h$。

## 取一次循环

令 $y_L=0$，$g$ 为 $N$ 个内部坐标的一次循环。由[逐圈迹 (1)](twist.md#置换迹)，恰有 $Z_g=Z\,\mathbb P(\mathcal A)$。此时 $h=1$，$c_1=1/2$，
$$
              \det(I-zg_0)=(1-z^N)/(1-z),\qquad
                        \det(I-g_0)=N.
$$
代入 (3) 得 (1) 第二行，再除以普通热迹得第一行。有限图上按配对表对每个真实键同时微分，$\beta\,\partial_\beta\log\mathbb P(\mathcal A)=\mathbb E(K\mid\mathcal A)-\mathbb E K$。在两端分别使用 (1) 即得 (2)。
