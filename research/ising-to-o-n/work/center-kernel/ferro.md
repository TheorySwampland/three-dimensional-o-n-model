# 由普通铁磁边选择三种固定测度

本页把[软约束](symbol.md)中的各固定测度都换成普通正铁磁相互作用。构造两种符号时，每个符号用两对自旋，交换两对的位置实现符号互换。其余固定测度仍然各用一对。以下固定 $N\ge2$、$\beta>0$，使用[正核特征](symbol.md#一正核特征与转移)中的归一化。

## 一　大耦合时的旋转不变分量

写 $r=x_1\cdot x_2$，令 $\nu_t$ 为密度正比于 $e^{tr}$ 的两点概率，$t>0$。记
$$
 \lambda_t=\|A_{\nu_t}\|,\qquad
       \mu(t)=\nu_t/\lambda_t,\qquad B_t=A_{\mu(t)},\qquad
       v_t=v_{\mu(t)},\qquad b_t=b_{\mu(t)}.
$$
置 $u(r)=b_{\omega_r}$，其中 $\omega_r$ 是固定内积的旋转轨道概率，$\widehat u(r)=u(r)/\|u(r)\|$，$G(r)=\|u(r)\|^2$。特别 $G(r)=g(r,r)$。取 $\kappa=(N-1)/2$。当 $t\to\infty$，
$$
 \begin{aligned}
  \lambda_t&=G(1)-\kappa G'(1)/t+O(t^{-2}),\\
  v_t&=\widehat u(1)-\kappa\widehat u'(1)/t+O(t^{-2}),\\
  b_t&=\lambda_t^{-1/2}v_t+O(t^{-2}).
 \end{aligned}                                                         \tag{1}
$$
而且 $G'(1)>0$，$\widehat u'(1)\ne0$。在**整体旋转不变子空间**上有
$$
             B_t=|v_t\rangle\langle v_t|+E_t,\qquad
          E_t\succeq0,\quad E_t v_t=0,\quad \operatorname{tr} E_t=O(t^{-2}).
                                                                         \tag{2}
$$

先说明光滑性。将 $(e_1,r e_1+z e_2)$ 的特征按正交群平均，关于 $r,z$ 实解析，且只含 $z$ 的偶次项。解析性可在任意有界复邻域直接按[特征级数](symbol.md#一正核特征与转移)一致收敛得到。取 $z^2=1-r^2$，给出直至端点的解析曲线 $u(r)$。$(0,0)$ 次特征为正的常数，$(1,1)$ 次特征取迹为正的常数乘 $r$，用这两个线性读数的比值即知 $\widehat u'(1)\ne0$。由[对角核公式](symbol.md#三选择端部辅助测度)，$G$ 在 $[0,1]$ 光滑，偶延拓后严格凸且二阶导数处处正，故 $G'(1)>0$。

$\nu_t$ 下 $z=1-r$ 的密度正比于 $e^{-tz}z^{\kappa-1}(2-z)^{\kappa-1}$，$0<z<2$。在 $z\le1$ 展开最后一个因子，其余区间指数小，得
$$
             \mathbb E z=\kappa/t+O(t^{-2}),\qquad
             \mathbb E z^2=O(t^{-2}).
$$
整体旋转不变空间上，$A_{\nu_t}$ 正是 $\mathbb E|u(r)\rangle\langle u(r)|$，因为可在两个槽上分别投到不变空间。置 $\bar u_t=\mathbb E u(r)$。扣去 $|\bar u_t\rangle\langle\bar u_t|$ 后是正协方差算子，迹为 $O(t^{-2})$。严格正核的首向量必在不变空间内，故 $\lambda_t=\|\bar u_t\|^2+O(t^{-2})$。把首向量方程投到 $\bar u_t^\perp$，得 $v_t=\bar u_t/\|\bar u_t\|+O(t^{-2})$，符号由正内积确定。用 $\bar u_t=u(1)-\kappa u'(1)/t+O(t^{-2})$ 及 $b_t=\bar u_t/\lambda_t$ 即得 (1)。余项的迹界由总迹减首值给出，证明 (2)。

## 二　交换两对的位置

取大参数 $M$，置 $t_i=M/i$，$i=1,2,3$，记 $w_i=v_{t_i}$，$B_i=B_{t_i}$，$\epsilon=1/M$。对不同 $i,j$ 有
$$
       r_{ij}:=\langle w_i,w_j\rangle
              =1-c(i-j)^2\epsilon^2+O(\epsilon^3),
       \qquad c=\kappa^2\|\widehat u'(1)\|^2/2>0 .                    \tag{3}
$$
这是单位向量的平方距离公式。下列三个量分别是符号的直接接合、通过中间测度的交叉项和对角项，
$$
 \begin{aligned}
   s'&=\|B_1^{1/2}B_3^{1/2}\|
                       =r_{13}+O(\epsilon^4),\\
   a'&=\langle w_1,B_2 w_3\rangle
                       =r_{12}r_{23}+O(\epsilon^4),\\
   b_i'&=\langle w_i,B_2 w_i\rangle
                       =r_{i2}^2+O(\epsilon^4)\qquad(i=1,3).
 \end{aligned}                                                       \tag{4}
$$

第一行须在全空间取范数。由[交叉核表示](symbol.md#一正核特征与转移)，该范数由两个两点测度之间的核给出。交叉核与转置之积严格正，故首奇异向量可取正且单纯，必整体旋转不变。极分解中的映射与旋转交织，所以只须在不变空间内估范数。此处下界是 $r_{13}$，上界的平方可用 $\operatorname{tr}(B_1 B_3)$。在 (2) 的分解中，首投影间迹为 $r_{13}^2$，首投影与余项的交叉迹至多 $\|E_{t_i}\|\|w_1-w_3\|^2=O(\epsilon^4)$，双余项也为 $O(\epsilon^4)$。这就得出第一行。后两行直接用 $E_{t_2}w_2=0$ 和 (2)。

现在用两对自旋，置
$$
       \mu_+=\mu(t_1)\otimes\mu(t_3),\qquad
       \mu_-=\mu(t_3)\otimes\mu(t_1),\qquad
       \mu_0=\mu(t_2)\otimes\mu(t_2).
$$
三者的特征算子都已首值归一。按[频数分组](gate.md)所需的 $s,a,b$，有
$$
 \begin{aligned}
       s=(s')^2&=1-8c\epsilon^2+O(\epsilon^3),\\
       a=(a')^2&=1-4c\epsilon^2+O(\epsilon^3),\\
       b=b_1'b_3'&=1-4c\epsilon^2+O(\epsilon^3).
 \end{aligned}
$$
两个对角项现在严格相等。故 $s b<a^2$ 对充分大 $M$ 成立，$0<a\le b\le1$ 由正算子 Cauchy 及固定测度的归一化得到。此后固定 $M$。[频数分组](gate.md)与[分组路径](route.md)的证明只需这组数值条件、两符号的互换对称性及各固定算子的单纯正首值，不用反转第二自旋的具体操作。于是每组占用的点对数由 $nD$ 增到 $2nD$，其它结论不变。

## 三　辅助点对和标志

取 $\rho=\mu(M),\ \tau=\mu(M/2)$。沿用[辅助测度](symbol.md#三选择端部辅助测度)的 $a_*,A,B$。由 (1) 和单位向量的内积公式，
$$
 \begin{aligned}
       B&=\log(\|b_\tau\|/a_*)=O(M^{-2}),\\
       A&=\log(a_*/\|b_\rho\|)
            =\tfrac12\log(\lambda_M/\lambda_{M/2})+O(M^{-2})
            =\frac{\kappa G'(1)}{2M G(1)}+O(M^{-2}).
 \end{aligned}
$$
因此增大固定 $M$ 可同时有 $A>10B\ge0$。

最后令 $\mu_{\rm in}=\mu(\beta)$，$\mu_{\rm out}=\mu(M)$。对[两层标志律](symbol.md#四标志读数)
$$
           dP(x,y)\propto h_{\rm out}(x)k(x,y)h_{\rm out}(y)
                                    \,d\mu_{\rm out}(x)d\mu_{\rm in}(y)
$$
有某个固定 $d>0$ 使
$$
           \mathbb E_P(x_1\cdot x_2)>1-d/2,\qquad
           \mathbb E_P(y_1\cdot y_2)\le1-d .                         \tag{5}
$$
事实上 $e^{-4\beta}\le k\le1$，由 $h_{\rm out}(x)=\int k(x,z)h_{\rm out}(z)d\mu_{\rm out}(z)$，其最大最小值之比至多 $e^{4\beta}$。故给定 $x$ 后 $y$ 的条件律相对 $\nu_\beta$ 至少为 $e^{-8\beta}$，对 $1-y_1\cdot y_2$ 给出与 $M$ 无关的正下界 $d$。给定 $y$ 后 $x$ 的条件律相对 $\nu_M$ 至多为 $e^{8\beta}$，所以 $1-x_1\cdot x_2$ 的均值为 $O(M^{-1})$。再增大 $M$ 即得 (5)。所有固定正耦合还可以都是 $\beta$ 的整数倍，只须让 $M$ 取 $6\beta$ 的整数倍。
