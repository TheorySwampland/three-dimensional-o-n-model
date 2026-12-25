# 保持一枚有号二点即可控制同一末窗的整行

**有限图推导，待复核。** 一根实轴及正交报告的设定同[一根空轴的指定接法](../reconnect/emptyaxis.md#指定接法的二次型)。以下允许保护的磁二点本来为零。在反射几何中，只要观察固定面上的正交分量，保护条件就自动成立。所需亏损也只用这一行。

## 一份报告

在有限铁磁球面图上，取无场轴 $X_i=\sqrt2 s_i^1$。记 $V_\pi(a,b)=\pi[X(a)X(b)]$，$\Pi_\pi(ab,cd)$ 为给定接法的四腿质量。记
$$
 \begin{aligned}
   R_\pi(ab,cd)&=V_\pi(a,b)V_\pi(c,d)-\Pi_\pi(ab,cd),\\
   C_\pi(a,b;c,d)&=\tfrac12[R_\pi(ac,bd)+R_\pi(ad,bc)],\\
   \Delta_\pi(f)&= C_\pi(f,f;f,f).
 \end{aligned}
$$
设 $\mu$ 为先验，$\pi$ 为给出报告后的后验。允许在空轴以外的全部真实坐标上作逐点高斯线性报告，含可预测强度及方向，或精确揭示每处若干正交投影。更一般地只需
$$
 \begin{gathered}
  C_\pi(a,b;h,h)\ge0\quad(a,b\ge0,\ h\ \text{任意实窗}),\\
  \mathbb E V_\pi=V_\mu,\qquad \mathbb E\Pi_\pi=\Pi_\mu
                                                               \tag{1}
 \end{gathered}
$$
且初始 $\mu$ 亦有第一行。对于上述报告，第一行由[指定路径的比较 (1)](../reconnect/emptyaxis.md#指定接法的二次型)，第二行用[先给定实际横轴的塔式性质](../cascade/depletion.md#一根空轴下的指定配对)，有限报告终时可用鞅收敛。

固定 $f\ge0$ 及实窗 $d$，定义
$$
           \epsilon=C_\mu(f,f;d,d)+\operatorname{Var}V_\pi(f,d).
$$
则
$$
 \boxed{\begin{aligned}
     \sup_{|a|\le f}\operatorname{Var} V_\pi(a,d)&\le2\epsilon ,\\
     \mathbb E\sup_{|a|,|b|,|c|\le f}|R_\pi(ab,cd)|
                              &\le 3\sqrt{\epsilon\,\mathbb E\Delta_\pi(f)} .
 \end{aligned}}                                                     \tag{2}
$$
第一式对 $0\le a\le f$ 时常数可取一。第一行取预定的 $a$，第二行则允许 $a,b,c$ 按报告选取。由于
$\mathbb E\Delta_\pi(f)\le\mu[X(f)^4]$，末项不要求整窗亏损小。三种接法相加也控制含一枚 $d$ 的整个四阶累积量。

确实 (1) 给出
$$
        \operatorname{Var} V_\pi(a,d)
                   =\mathbb E C_\pi(a,a;d,d)-C_\mu(a,a;d,d).
$$
在 $a=f$ 时右侧的第一个量就是 $\epsilon$。对 $\mu$ 或 $\pi$，把前两窗按单点基展开，若 $|a|\le f$，由逐项正性有
$|C_\pi(a,a;d,d)|\le C_\pi(f,f;d,d)$。这就证明第一行。

对 $|a|,|b|,|c|\le f$，把 $a,b$ 按单点基展开，在每对点的 $c,d$ 二次型上作 Cauchy，再对点对求和作 Cauchy，得到
$$
         |C_\pi(a,b;c,d)|^2
             \le C_\pi(f,f;c,c)\ C_\pi(f,f;d,d)
             \le \Delta_\pi(f)\ C_\pi(f,f;d,d).
$$
最后一步用 $C_\pi(f,f;c,c)= C_\pi(c,c;f,f)$。而
$$
         R_\pi(ab,cd)= C_\pi(a,c;b,d)+C_\pi(b,c;a,d)
                                            - C_\pi(a,b;c,d).
$$
取绝对值、上确界和期望即得第二行。

## 两种使用方式

第一种，把[逐点直线报告](../cascade/oneaxis.md#终局圆周)中要保持的 $X(f)^2$ 改成 $X(f)X(d)$，即在软投影中取局部向量 $\operatorname{Cov}_\pi(X(f)X(d),V_i)$，这里 $V_i$ 记实际横轴表。因为所保护读数在每个有限图上有界，投影、紧性和终局各点至多余下一条直线的论证不变。于是 $V_\pi(f,d)=V_\mu(f,d)$ 几乎处处，$\epsilon$ 就是初始的一行开路差。对任一预定 $|a|\le f$，由 Doob，
$$
       \mathbb E\sup_{t\le\infty}
                  |V_{\pi_t}(a,d)-V_\mu(a,d)|^2
                               \le8 C_\mu(f,f;d,d).
$$

第二种，设图具有保权的对合反射，$f$ 偶，$d$ 奇。仅给出反射固定点集上除 $X$ 以外的全部真实坐标，或任意仍满足 (1) 的此类报告。每份后验在交换两侧时不变，故 $V_\pi(f,d)=V_\mu(f,d)=0$。还可以同时使用多枚奇窗，无需再作随机投影。取正侧支持的 $a$ 和 $g$，以 $\theta$ 记点反射并取 $d=g-\theta g$。给出固定点集上**所有**实际自旋之后，若两侧条件独立，条件律互为镜像，则
$$
        V_\pi(a,d)=
           \mathbb E_\mu\!\left[
            \operatorname{Cov}_\mu\big(X(a),X(g)\mid
                          \text{固定点集全部自旋}\big)
                                    \ \middle|\ \text{报告}\right].
$$
这是在给定全部面自旋后，把负侧一项换成两份条件均值的乘积。故 (2) 在此处给出了该条件协方差再预测的方差界。

特别对零场 $N\ge2$，若所有固定磁窗的联合矩收敛到旋转对称高斯，正交两轴可把指定接法写成实际四腿期望
$\Pi_\mu(fd,fd)=\mu[X(f)X(d)Y(f)Y(d)]$，其中 $Y$ 与 $X$ 同单位。因而 $C_\mu(f,f;d,d)\to0$。这时即使只保护奇窗和偶窗之间恒零的一项，整行差也按 (2) 趋零。上述第二种用法不声称给出整面 $X$ 轴以后仍有这一方差结论。
