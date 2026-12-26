# 一轴不读符号时的整张条件二点矩阵

**研究推导，待复核。** 三维最近邻单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的偶周期热力学极限。采用[整层选择](predict.md#结论)的 W、可积二荷纪录、双层图 $Q$、$X,X',P$ 及 $q_*-q\ge\delta s$ 的条件。$s=1-q\ge\tau=\eta^2,\ \epsilon=\sqrt{\tau/s},\ r=s+\epsilon$，$h$ 沿第一轴。选任一横轴 $a$。令 $\mathcal A$ 为第二层除第 $a$ 轴符号以外的全部资料，允许读该轴的绝对值。用列向量 $X^a$ 表第一层这一轴，记
$$
                A=\mathbb E_Q[X^a(X^a)^{\mathsf T}\mid\mathcal A],
                    \qquad \beta=v^{\mathsf T}A v .
$$

## 结论

对于每个 $0<c<1/2$，
$$
        \boxed{\quad
           \mathbb E_Q\|PAP\|_{\rm F}^2\lesssim_c r^c,\qquad
           \mathbb E_Q\|A-\beta vv^{\mathsf T}\|_{\rm F}^2
                                                   \lesssim_c r^{c/2} .
              \quad}                                                \tag{1}
$$
使用的关键是条件矩阵 $A$ 为非负列的外积和。若给出完整第二层，下面的有号投影比较 (4) 仍成立，但这里的外积分解没有得到。结论也适用于 $\mathcal A$ 的子资料，按条件 Jensen 即知。

## 在任意两根窗上保留高斯主项

取任意有限图，可以有确定半径和任意实场。取同一空轴的两个非负磁窗 $Z,U$，设方差有界，$e=(-\operatorname{cum}_4 Z)^{1/4}$。对实数 $x,y$ 一致有
$$
      \boxed{\quad
       \log\mathbb E e^{xZ+yU}
         \le\tfrac12\mathbb E(xZ+yU)^2+
                 C e (|x|+|y|)^3 + C e^2 (|x|+|y|)^4 .
        \quad}                                                      \tag{2}
$$
这里 $U$ 不必受 $Z$ 逐点控制，也没有要求 $x,y$ 同号。

使用[高斯磁窗的行列式](../largefield/gauss.md#两个正方向之间的矩阵)及该页记号，在 $Z,U$ 两窗分别取矩阵 $D,E$，过渡矩阵 $C_0$。取实 Laplace 参数 $x,y$，除去两份单窗的行列式后，由 Schur 补得到
$$
         \det(I+x y\,R_D C_0^{\mathsf T} R_E C_0),
          \qquad R_D=(I+\mathrm i xD)^{-1},
                 \quad R_E=(I+\mathrm i yE)^{-1}.
$$
确实在该逼近上，配分除常数项等于
$$
   \det\begin{pmatrix}
          I+\mathrm i xD &\mathrm i x C_0^{\mathsf T}\\
          \mathrm i y C_0&I+\mathrm i yE
       \end{pmatrix},
$$
由 $\det(I+AB)=\det(I+BA)$ 得到。$R_D,R_E$ 为收缩。所引 (2) 给 $\|C_0\|_{S_4}^2\lesssim e$，范数估计一律取逼近的上极限。故
$$
 \begin{aligned}
     \|R_D C_0^{\mathsf T} R_E C_0\|_{\rm F}&\lesssim e,\\
   |\operatorname{tr}(R_D C_0^{\mathsf T} R_E C_0)-
                                   \operatorname{tr}C_0^{\mathsf T}C_0|
                                    &\lesssim (|x|+|y|) e .
 \end{aligned}
$$
第二行逐次用 $R_D-I=-\mathrm i xD R_D$ 及 $E$ 的相同等式，再用 $D,E$ 的二范数和两枚过渡的四范数。最后对任意复矩阵 $L$ 用
$$
       \log|\det(I+L)|\le \Re\operatorname{tr} L+\|L\|_{\rm F}^2/2 ,
$$
这是对特征值的 $|1+z|^2\le e^{2\Re z+|z|^2}$ 及 Schur 三角化。传到极限，用 $\operatorname{tr}C_0^{\mathsf T}C_0\to\mathbb E ZU$ 及两份单窗的次高斯界即可得 (2)。

## 以初图磁核作单位的自适应选择

用 $\mu$ 表单层初图加 $h\cdot M$ 的真实律，横向磁核为
$T=\mathbb E_\mu Y^a (Y^a)^{\mathsf T}$，$K$ 为相应零场核。由[单张图上的磁核比较 (1)–(2)](strong.md#一张有限图上的比较)及[平方收敛](strong.md#两次正分解)，
$$
          T(w,w)\lesssim K(w,w)\quad(w\ge0),\qquad
                        \|T\|_{\rm F}+\|K\|_{\rm F}\lesssim1 .
$$
对 $Z=Y_v^a$ 有 $-\operatorname{cum}_4 Z\lesssim\tau^2$。事实上单层按 $h$ 倾斜后再沿同一窗加横向 $x$ 场，配分比在原零场根乘积中将 $|h|^2$ 换为 $|h|^2+x^2$。根参数只会变小。

取 $w\ge0$ 归一到 $K(w,w)=1$。由 $Kv=v$，$0\le v^{\mathsf T}w\le1$。令
$$
                      L_0=P T P+\epsilon^{2/3}K .
$$
设 $l=L_0(w,w)$。对 $(Z,U)=(Y_v^a,Y_w^a)$ 取
$$
       (x,y)=\frac{\pm 1}{\sqrt{s l}}(-v^{\mathsf T}w,1)
$$
于 (2)。因 $e\lesssim\eta$，有 $s e/(s l)^{3/2}\lesssim\epsilon/l^{3/2}\le1$，$s e^2/(s l)^2\lesssim\epsilon^2/l^2\le1$。二阶主项乘 $s$ 后也至多 $1/2$，故
$$
        s\log\mathbb E_{\mu}
          \exp\!\left\{\frac{\pm w^{\mathsf T}P X^a}{s\sqrt l}\right\}
                         \lesssim1.                                 \tag{3}
$$

对第二层全部资料 $\mathcal F'$，有
$$
    \boxed{\quad
        U_*=\sup_{w\ge0,\ w\ne0}
          \frac{\mathbb E_Q[(w^{\mathsf T}P X^a)^2\mid\mathcal F']}
               {L_0(w,w)},\qquad
                       \|U_*\|_{L^p(Q)}\lesssim_p1
                         \quad(1\le p<\infty).
      \quad}                                                        \tag{4}
$$
确实给定第二层，可取达到上确界一半的 $w$。$K$ 在非零非负列上有严格正值，可按紧球面上的可数稠密集选择。对该 $w$ 归一化后，在两份 $\mu$ 的乘积律下给定第二层用 (3)，仍得相同上界。回到 $Q$ 用[一层自适应选择](predict.md#一层自适应选择)的密度分割，得到 $w^{\mathsf T}P X^a/\sqrt l$ 的一致小指数矩，再用条件 Jensen 即得。于是对 $U_0=\mathbb E_Q[U_*\mid\mathcal A]$ 有
$$
                     w^{\mathsf T}PAP w\le U_0 L_0(w,w)
                               \qquad(w\ge0).                       \tag{5}
$$

## 在非负外积上求和

给定 $\mathcal A$ 以后，再给定第一层除第 $a$ 轴符号以外的全部自旋资料。余下符号是两层合起来的零场铁磁 Ising。对其做[符号簇分解](strong.md#两次正分解)，再对额外资料取条件平均，得到 $A$ 是非负列的外积的正积分。这里既没有把 $PAP$ 当成逐项非负，也不要求两层各自的符号独立。

首先 $\beta$ 有全部固定高矩，由条件 Jensen、横向主模 [方差和差模式](center.md#真竖边图上的小值事件)及非负窗的单轴次高斯界得到。而
$$
           w^{\mathsf T}Aw\le 2 U_0 L_0(w,w)
                                     +2 \beta(v^{\mathsf T}w)^2
                                             \qquad(w\ge0).
$$
与 $A$ 取迹乘积，因 $\|L_0\|_{\rm F}\lesssim1$，得 $\|A\|_{\rm F}\lesssim U_0+\beta$，亦有全部固定高矩。再直接将 (5) 与 $A$ 取迹乘积，得到
$$
           \|PAP\|_{\rm F}^2
                   \le U_0\big(\operatorname{tr}(PAP T)
                                  +\epsilon^{2/3}\operatorname{tr}(AK)\big).
$$
两迹均非负且有全部固定高矩。第一项的迹在平均后至多是 $C\sqrt r$，因为
$$
           \mathbb E_Q\operatorname{tr}(PAP T)
               \le \|P(\mathbb E_Q A)P\|_{\rm F}\,\|T\|_{\rm F}
               \lesssim\sqrt r
$$
由[补偿图的整核估计 (1)](center.md#结论)。用 Hölder 与插值，乘上 $U_0$ 后得 (1) 第一项。由 $\|P A v\|^2\le\beta\|PAP\|_{\rm F}$ 与 Cauchy 即得第二项。

这里允许将 $a$ 的符号从第二层换成第一层来保留，但相应地 (1) 控制的是另一层。若同时读出两层的全部绝对值，(3) 的自适应选择不再适用。单靠本页尚未控制两层重叠的条件方差。
