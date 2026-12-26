# 用法向平移控制面片的转角

**条件定理，研究推导待复核。** 只用三维磁场律的欧氏不变性、关于任意平面的反射正性，以及[零面磁场芽的反射恒等](../fixed/sheet.md#整面与局部记录)。在本文的三维自由 XY 下可由 W、U 取得。以下均按真场上的欧氏运动作用，$T_t$ 表沿面法向平移 $t$，$R_\theta$ 表绕过原点的一条面内轴转角 $\theta$。记 $X$ 为原平面芽。$K_L$ 是面上以原点为心的半径 $L$ 圆盘。

## 全部二阶面片

任取 $L>0$，$V\in L^2(\mathcal J_{K_L})$。则对 $|\theta|\le 1/8$，
$$
        \boxed{\quad
              \|R_\theta V-V\|_2\le 3\sqrt2\,\|T_{10L|\theta|}V-V\|_2 .
              \quad}                                                \tag{1}
$$
常数没有优化。不要求存在角导数或时间导数。

先取实 $V$，在垂直转轴的截面上用 $u+iz$ 作坐标，实轴在原平面内。$R_{\gamma,a}$ 表绕 $u=a$ 处与原轴平行的直线转角 $\gamma$。取 $2L\le|a|\le 6L$，$|\gamma|\le1/8$。关于这两张平面的角平分面作反射，记为 $\rho$，在截面上以 $z=(u-a)\tan(\gamma/2)$ 为镜。由于原面反射逐个固定 $V$，
$$
                               \rho V=R_{\gamma,a} V .
$$
原面圆盘和它的法向平移 $t=\pm10L|\gamma|$ 严格分居镜面两边，符号取使其越过镜面的一侧，$\gamma=0$ 时结论直接成立。由反射正性，
$$
 \begin{aligned}
          E[V T_t V]^2
              &\le E[V\rho V]\,E[(\rho T_tV)T_t V]\\
              &\le E[V R_{\gamma,a} V]\ \|V\|_2^2 .
 \end{aligned}
$$
确实取同侧的 $V,\rho T_t V$ 作反射内积的 Cauchy。不必把 $V$ 表示为等时线性磁迹的函数，因紧片芽可在留有正距的该侧作二阶逼近。由 $-1\le x\le1$ 时 $1-x^2\le2(1-x)$，得到
$$
           \|R_{\gamma,a}V-V\|_2\le
                          \sqrt2\,\|T_{10L|\gamma|} V-V\|_2 .
                                                                    \tag{2}
$$
法向正、负平移差有相同范数。

取 $\gamma=\theta/3$，$a=3L,\ b=-2a\cos\gamma$，则
$$
              R_\theta=R_{\gamma,a}\,R_{\gamma,b}\,R_{\gamma,a}.
$$
代入截面仿射式 $z'\mapsto e^{i\gamma}z'+(1-e^{i\gamma})a$，三项平移恰好相消。两根轴的距离均符合 (2)。由酉性及三角不等式，再用
$$
                 \|T_t V-V\|_2^2
                               =2\langle V,(1-P_{|t|})V\rangle
$$
随 $|t|$ 不减，得 (1)。$P_t$ 是[整面热半群](../membrane/form.md#以整面作投影)。实、虚部分别使用即可。

## 较低矩和近似面片

对 $1<b<2$，$V\in L^b(X)$ 实值，设
$$
      d_b(L)=\inf_{B\in L^b(\mathcal J_{K_L})}\|V-B\|_b,\qquad
             \omega_b(t)=\sup_{|u|\le t}\|T_uV-V\|_b .
$$
由 (1) 有
$$
        \boxed{\quad
       \|R_\theta V-V\|_b
           \le C_b\|V\|_b^{1-b/2}\,[d_b(L)+\omega_b(10L|\theta|)]^{b/2}.
               \quad}                                              \tag{3}
$$
取 $B=E[V\mid\mathcal J_{K_L}]$，则 $\|B\|_b\le\|V\|_b$ 且误差至多 $2d_b(L)$。对 $B$ 的有号 $b/2$ 次幂用 (1)。有号幂 $J_c(x)=\operatorname{sgn}(x)|x|^c$ 在 $0<c<1$ 时满足 $|J_c(x)-J_c(y)|\le C_c|x-y|^c$，故右端至多为常数乘 $[d_b(L)+\omega_b(10L|\theta|)]^{b/2}$。反向使用
$$
           |J_{2/b}(x)-J_{2/b}(y)|
               \le C_b\left(|x|^{2/b-1}+|y|^{2/b-1}\right)|x-y|
$$
及 Hölder 即得 (3)，换回 $V$ 的误差由 $d_b(L)\le\|V\|_b$ 吸收。

## 由热模到真实时间模

设 $\|V\|_b\le C$，$0<\sigma<1/2$，且 $\|(1-P_t)V\|_b\le C t^\sigma$ 对 $0<t\le1$ 成立。那么
$$
                        \omega_b(t)\le C'_{b,\sigma}t^\sigma .
                                                                    \tag{4}
$$
先对任意实 $f\in L^b(X)$ 证明
$$
        \|T_u f-f\|_b^2
             \le C_b \|f\|_b\,\|(1-P_{|u|})f\|_b .                  \tag{5}
$$
对实数 $x,y$ 有
$$
       (x-y)(J_{b-1}(x)-J_{b-1}(y))
                \ge (b-1)(|x|+|y|)^{b-2}|x-y|^2.
$$
取 $x=T_u f,\ y=f$，左端期望为 $2E[J_{b-1}(f)(1-P_{|u|})f]$，由两层交换和整面条件投影。右端用 Hölder 恢复 $b$ 阶范数，得 (5)。

对 $h=2^{-j}$，$j\ge1$，把 $V$ 展成 $P_1 V$ 和各 $f_h=P_h(1-P_h)V$ 的和。由热模假设，$\|f_h\|_b\le C h^\sigma$。由[复热半群的插值界](causal.md#泊松核的高阶导数)及 Cauchy，
$$
           \|(1-P_u) f_h\|_b\le C_b h^\sigma\min(1,u/h),\qquad u>0.
$$
正时间 $P_1 V$ 可用同一式的 $h=1$。故 (5) 后每档至多付 $C_b h^\sigma\min(1,\sqrt{u/h})$。将 $h$ 在 $u$ 处分开求和，由 $\sigma<1/2$ 得 (4)。于是若还对 $L\ge1$ 有 $d_b(L)\le C L^{-\delta}$，则取 $L=|\theta|^{-\sigma/(\sigma+\delta)}$，由 (3) 得
$$
             \|R_\theta V-V\|_b
                   \le C'|\theta|^{b\sigma\delta/[2(\sigma+\delta)]}.
                                                                    \tag{6}
$$
这个推论只给严格正的转角幂。
