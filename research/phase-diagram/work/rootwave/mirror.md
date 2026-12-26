# 一侧实场撤到零的代价与同场的横向响应

研究推导，待复核。取有限零场铁磁球面图，任意固定整数 $N\ge2$。设图关于一切面反射正，$f,g$ 为镜像的一对非负场表，分别支在两半，可在镜面上有共同支撑。写 $X_f=\sum f_i X_i$，$Y$ 为另一正交轴。设
$$
 \begin{aligned}
   F(r,s)&=\log\langle e^{r X_f+s X_g}\rangle_0,\\
   D(r,s)&=\tfrac12[F(r,r)+F(s,s)]-F(r,s),\\
   B(r,s)&=r s\langle Y_fY_g\rangle_{r f+s g},\qquad B(t)=B(t,t).
 \end{aligned}
$$
下标 $r f+s g$ 表示实场沿 $X$ 轴。$D$ 是半图配分向量的归一内积的负对数，特别非负。这里 $D$ 和[互补单荷增压](surface.md)取的是不同外场。

## 单边的虚角

对 $r\ge s>0$ 和任意 $\theta>0$，有
$$
 \boxed{\quad
      \frac{\theta^2}2 B(r,s)
              \le D(r,s)+\sinh^2\theta\,B(s).
        \quad}                                                       \tag{1}
$$
因此对任意 $0<\alpha\le1$ 有绝对常数 $C$ 使
$$
 \boxed{\quad
 0\le D(h,0)
 \le \int_0^h\frac{dr}r\int_0^r B(r,s)\frac{ds}s
 \le C e^{C/\alpha^2}\int_0^h (h/t)^\alpha B(t)\frac{dt}t.
      \quad}                                                         \tag{2}
$$
第一项的 $2D(h,0)=F(h,h)-2F(h,0)$ 是实场等分前后的增压差。(2) 对所有 $N$ 成立，使用小场横向响应的带权积分。对于 $N=2,3,4$ 可用[两端相对角 (2)](../../../ising-to-o-n/work/ising-ii/vector.md#两端相对角)及其 XY 输入直接按 $B(h)$ 上估。

以 $L_{r,s}(\theta)$ 表示将第二组实场改成 $s(\cosh\theta X_g+\mathrm i\sinh\theta Y_g)$ 后的对数增压，相对 $F(r,s)$ 归一化。由[任意两组场 (1)](../response/release.md#两次添加的顺序)有
$$
                 L_{r,s}(\theta)\ge \theta^2 B(r,s)/2.
$$
将整个虚角放在第二半，反射 Cauchy 的第一项只用未转角的 $r$ 场，第二项中对面取复共轭，两半相对虚角为 $2\theta$。故
$$
         L_{r,s}(\theta)\le D(r,s)+\tfrac12 L_{s,s}(2\theta).
$$
由[实场矩阵 (2)](pencil.md#一张矩阵的两次压缩)及 $\log(1+x)\le x$ 有 $L_{s,s}(2\theta)\le 2\sinh^2\theta\, B(s)$，即得 (1)。若镜面上两表有共同支撑，可把两份场腿分开贴在同一顶点。等价地，有限图上把该点复制、两份各带一条场腿，再以趋于无穷大的铁磁耦合强制一致，归一配分及其固定阶导数均收敛，故矩阵上界仍成立。

## 三角区域内的吸收

对 $r\ge s\ge0$，反射对称性和[纵横协方差比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)给
$$
 D(r,s)=\tfrac12\int_s^r\!\!\int_s^r F_{12}(x,y)\,dx\,dy
         \le\int_s^r\frac{dx}x\int_s^x B(x,y)\,\frac{dy}y.
$$
用带权量
$$
       U=\int_0^h (h/r)^\alpha\frac{dr}r
                               \int_0^r B(r,s)\frac{ds}s .
$$
它在有限图上有限，因为 $B(r,s)\le C_{f,g}rs$。在 (1) 取
$$
     \theta=K+\tfrac\alpha4\log(r/s),\qquad
                      K=16/\alpha^2 .
$$
令 $V(r)=\int_0^r B(r,s)ds/s$。将 $D(r,s)$ 上估为 $\int_0^r V(x)dx/x$，则 (1) 中第一项对 $U$ 的贡献至多
$$
   \frac8{\alpha K}\int_0^h (h/r)^\alpha \frac{dr}r
                         \int_0^r V(x)\frac{dx}x
           \le\frac8{\alpha^2 K} U=\tfrac12 U .
$$
第二项先对 $s\le r\le h$ 中的 $r$ 积分，用
$$
    (h/r)^\alpha e^{2\theta}
      = e^{2K} (h/s)^\alpha(s/r)^{\alpha/2}
$$
得到 $U\le C e^{C/\alpha^2}\int_0^h (h/t)^\alpha B(t)dt/t$，故 (2) 成立。证明实际还控制了左侧的 $U$，对 $r/s$ 没有取固定截断。

## 三维周期半盒

在偶边长 $L$ 的立方环面取 $f,g$ 为第一轴两个相对半盒指示表，$A=L^2$，令 $P_L(h)=L^{-3} F(h,h)$。设 $P$ 为体实场增压，
$$
       J(t)=\tfrac12 t^2\sum_{x\in\mathbb Z^3}|x_1|T_t(x),
$$
$T_t$ 为齐次场 $tX$ 下单个横向分量二点。对 $0<\alpha<1/2$，
$$
 \boxed{\quad
   0\le \limsup_{L\to\infty}
              \frac{L^3 P_L(h)-2F(h,0)}A
       \le C e^{C/\alpha^2}\int_0^h(h/t)^\alpha J(t)\frac{dt}t .
       \quad}                                                        \tag{3}
$$
左侧只撤去半盒的实场，未删任何键。固定正场有 $B(t)/A\to2J(t)$，由[实际切面计数](../response/release.md#真正的两半盒)及[实场指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)。换极限时 $B(t)/A\lesssim \sqrt t$ 在 $t\le 1$ 且逆温在正紧区间一致。确实由[撤去反荷的比较](../response/release.md#两次添加的顺序)以固定虚角上估，再用[有限盒表面上界 (1)](upper.md#有限盒和体极限)取 $\mu=\sqrt t$ 即可，因 $P_L(c t)\le c t$，$g_L(\mu)\lesssim\mu^2$ 由逐边取模。故可用控制收敛。

特别对任意 $\gamma>0$ 有
$$
   \int_0^a h^{-\gamma}
      \limsup_L\frac{L^3 P_L(h)-2F(h,0)}A\,\frac{dh}h
       \le C_\gamma\int_0^a h^{-\gamma}J(h)\frac{dh}h .
$$
取 $\alpha=\min(\gamma/2,1/4)$ 交换积分即可。这一步比较的是实场面的误差，尚不能把左侧直接换成互补单荷的表面压强 $\Sigma(h)$。
