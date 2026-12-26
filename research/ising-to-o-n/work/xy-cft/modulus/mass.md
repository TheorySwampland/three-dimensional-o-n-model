# 反向嵌入的临界质量尾

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。沿用[反向支撑](../weakform/reverse.md)和[两份 Bessel 边界](bessel.md)，令 $g(r)=c_d e^{-r^2}$ 在 $r^{2d-1}dr$ 中归一，$d=\Delta-1/2\in(0,1/4)$。$\mathsf M$ 表物理质量。记外整锥的标准质量 $h=\eta(1)$ 和模半幂压缩 $r_*=\rho(1)$，其中 $d\rho=e^{-\pi\lambda}d\eta$ 是[偶的贴边谱](../atlas/spectrum.md#结论)，此处积分掉形状。$1-h$ 为一次空间上的复退化份额，$h-r_*$ 为有限偏移的损失。

## 结论

令 $T_\theta=A_\theta+i C_\theta$，$V_\theta=A_\theta+C_\theta\mathcal L$。有确定的正数
$$
      k_d=\left(\frac{2^dc_d}{\Gamma(1-d)\sin(\pi d)}\right)^2
                                      \frac{1-2^{-2d}}{2d}
$$
使
$$
 \boxed{\quad
       M^{2d}\|\mathbf1_{[M,2M]}(\mathsf M)V_\theta g\|^2
            =k_d\|C_\theta\|^2+O_d(M^{-2})\qquad(M\ge1).
       \quad}                                                       \tag{1}
$$
误差对全部 $\theta$ 一致。进一步，
$$
 \boxed{\quad
       \liminf_{L\to\infty}\ \inf_{u\in\mathbb R}
          \frac1L\int_u^{u+L}\|C_\theta\|^2\,d\theta
                                \ge \frac{h-r_*}{2}.
       \quad}                                                       \tag{2}
$$
因此只要外标准部分在一次空间占满，即 $h=1$，若非共形，则在任意同时趋于无穷的角区间长度和质量尺度上，(1) 左侧的角平均下极限均至少为 $k_d(1-r_*)/2>0$。

还有不需长角平均的版本。用[末节](#一枚固定向量)中 $b(\lambda)=i\tanh(\pi\lambda)$ 的反向算子 $V_b$，定义一枚固定向量
$$
                X=V_0g+i V_b g .
$$
则
$$
     \lim_{M\to\infty}
       M^{2d}\|\mathbf1_{[M,2M]}(\mathsf M)X\|^2
                                      \ge c_d'(h-r_*)^2 .           \tag{3}
$$
若 $h=1$，对这一枚向量沿任意一列质量带有左侧下极限为零，特别若 $X\in\operatorname{Dom}\mathsf M^d$，便有全阶磁共形。未从 W 取得 $h=1$ 或临界尾上界。若 $h<1$，零尾只排除非零的有限偏移，尚需排除退化部。

## Dirichlet 边界贡献

记 $\nu=1-d$。由[反向的两份质量嵌入 (2)](bessel.md#两个扩张)，
$$
            V_\theta g=
             (a_\theta-\cot(\pi d)c_\theta)\mathcal H_Ng
                       -\csc(\pi d)c_\theta\mathcal H_Dg .
$$
$a_\theta,c_\theta$ 的范数至多为一，并且 $c_\theta^*c_\theta=\|C_\theta\|^2 1$。$\mathcal H_Ng=c_d2^{-d}e^{-m^2/4}$。另一份有
$$
 \begin{aligned}
       \mathcal H_Dg(m)
          &=\frac{c_d\,2^{-(1+\nu)}m^{2\nu}}{\Gamma(\nu)}
                      \int_0^1(1-y)^{\nu-1}e^{-m^2 y/4}dy\\
          &=\frac{c_d2^d}{\Gamma(1-d)}
                               m^{-2d}\big(1+O_d(m^{-2})\big)
                                              \qquad(m\ge1).       \tag{4}
 \end{aligned}
$$
第一式把 $r^{-2\nu}$ 写成 $\int_0^\infty t^{\nu-1}e^{-tr^2}dt/\Gamma(\nu)$，施以 $\mathcal H_{2(2-d)}$ 的高斯公式，再取 $y=(1+t)^{-1}$。积分在 $X_{2-d}$ 中按范数收敛，因为正无穷的范数被积式为 $O(t^{\nu-1-(1+\nu)/2})$ 且 $\nu<1$。第二式在 $y<1/2$ 用 $(1-y)^{\nu-1}=1+O_d(y)$，余段指数小。

在质量带 $[M,2M]$ 取范数平方，使用 $m^{2d-1}dm$，Neumann 项和交叉均指数小，(4) 给 (1)。还可见 $V_\theta g\in\operatorname{Dom}\mathsf M^d$ 恰当 $C_\theta=0$。临界端不由低于 $d$ 的任一固定幂代替。

## 偏移正负两边的共同部分

取任一实一次单位向量 $f$。由[整锥的谱权 (4)](../weakform/poisson.md#整锥模共轭磁腿的谱权)，
$$
         T_\theta f=e^{i\theta B_\infty} T_0 f,\qquad
       \bar T_\theta f=j_0 T_\theta f .
$$
这里用质量重数空间上的偏移表示，$j_0$ 是楔模共轭留下的实结构。第一条轨道的频率谱律为 $e^{-\pi\lambda}d\rho$，第二条是其反射 $e^{\pi\lambda}d\rho$。两者质量均为 $h$。因此
$$
       2\|C_\theta\|^2
            =h-\Re\langle T_\theta f,\bar T_\theta f\rangle .
$$

两份轨道内积在任意长区间上的均值，其绝对值上极限至多为两份谱律平方根的内积 $r_*$，上极限对区间起点一致。说明如下。把两轨道的谱参数按同一张有限区间表分割。在任意两段间有正距离且都紧时，交叉平均为 $O(1/L)$。确实设两限制生成元为 $P,Q$，两段按 $P<Q$ 排列，其间的有界配对算子为 $B$，则
$$
        Z=\int_0^\infty e^{tP}B e^{-tQ}dt
$$
按范数收敛，且 $PZ-ZQ=-B$。对 $e^{-i\theta P}Z e^{i\theta Q}$ 求导即可，起点不影响上界。取分割端点为共同无原子点，去掉端点邻域和远尾后任意两段有正距。删去部分的误差由两向量相应谱质量的平方根控制。于是送 $L\to\infty$ 再恢复删去部分，上极限只剩同段的 Cauchy 上界之和，
$$
            \sum_I
               \sqrt{\int_I e^{-\pi\lambda}d\rho
                                \int_I e^{\pi\lambda}d\rho}.
$$
在紧段上缩小网格，每项夹在 $\rho(I)$ 和 $e^{\pi |I|/2}\rho(I)$ 之间。余尾由两份有限谱律控制。得到所称上盖，故有 (2)。

## 一枚固定向量

先看仅用实时间积分的一枚备选。写 $T_e=\int_0^\infty e^{-\theta}T_\theta d\theta=A_e+i C_e$，按强积分。由反实分解，
$$
         \|C_0+i C_e\|^2=\|C_0\|^2+\|C_e\|^2 .
$$
确实 $C_0^*C_e$ 与磁一次质量和伸缩交换，是标量，且保持实结构，故是实标量。对 $X_e=V_0 g+i(A_e+C_e\mathcal L)g$ 使用 (4)，所得临界质量尾系数就是上式右边乘 $k_d$。

另一方面，取上述实单位向量 $f$，
$$
 \begin{aligned}
    -\Im\langle T_0 f,T_e f\rangle
      &=-\int\frac{\lambda}{1+\lambda^2}e^{-\pi\lambda}d\rho\\
      &=\int\frac{\lambda\sinh(\pi\lambda)}{1+\lambda^2}d\rho .
 \end{aligned}
$$
这一积分严格检测所有非零有限偏移，但远端的系数会损失一个 $\lambda$。为得到 (3) 的统一常数，下面将单次指数平均改用有界奇谱权。

取 $b(\lambda)=i\tanh(\pi\lambda)$，并改以
$$
      T_b=b(B_\infty)e^{-\pi B_\infty}s J=A_b+i C_b,\qquad
             V_b=A_b+C_b\mathcal L
$$
表示第二枚反向算子。这里 $s$ 是标准投影。因 $b(-\lambda)=\overline{b(\lambda)}$，可在 $L^2(2\cosh(\pi\lambda)d\rho)$ 中用 $e^{i\theta\lambda}$ 的有限实线性组合逼近。确实从复系数逼近与其共轭反射取均值即可。由[偏移谱权的连续性](../weakform/poisson.md#整锥模共轭磁腿的谱权)，$T_b,V_b$ 均为相应算子在范数中的极限，[两份质量分解 (2)](bessel.md#两个扩张)和 (4) 的尾计算均可用。对这份权，
$$
   \begin{aligned}
      -\Im\langle T_0 f,T_b f\rangle
         &=\int\tanh(\pi\lambda)\sinh(\pi\lambda)d\rho
                       \ \ge\ h-r_*,\\
      |\Im\langle T_0 f,T_b f\rangle|
         &\le \|C_0\|+\|C_b\| .
   \end{aligned}
$$
最后一行用 $A_0,A_b,C_0,C_b$ 的实结构和两个实部的范数至多为一。故在 $X=V_0g+iV_b g$ 上，(3) 的常数可取 $k_d/2$。仅用指数平均的 $X_e$ 也有零尾判据，未对它声称同样的定量下界。
