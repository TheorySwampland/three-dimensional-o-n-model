# 两根磁窗中一根近高斯时的带号大场上界

**研究推导，待复核。** 在有限铁磁球面图上，允许确定半径和任意实背景场，至少留一根共同的空轴。取空轴上两根非负窗 $Z,U$，设
$$
        \mathbb E Z^2,\mathbb E U^2\le C,\qquad
              (-\operatorname{cum}_4 Z)^{1/4}\le C\eta ,
                    \qquad 0<\eta<1/2 .
$$
只要求 $Z$ 近高斯。则在 $|x|+|y|\le C/\eta$ 一致有
$$
 \boxed{\qquad
    \log \mathbb E e^{xZ+yU}
     \le \tfrac12\mathbb E (x Z+y U)^2+
        C'\,\frac{x^2+y^2}{\sqrt{\log(1/\eta)}} .
       \qquad}                                                      \tag{1}
$$
常数只需依赖 $C$。特别可取 $y=-x$，且 $\eta |x|$ 允许停在任意固定紧区间。与[两根窗的全轴界 (2)](../harmonic/mask.md#在任意两根窗上保留高斯主项)相比，关键是在对数行列式中，只把小奇异值付给二次余项。下面从同一对矩阵在许多剂量上的方差非负得到所需的奇异值尾部。

## 过渡矩阵

用[两根磁窗的行列式表示](../largefield/gauss.md#两个正方向之间的矩阵)。先在多项式逼近上操作，所有范数上界均指过逼近极限的上极限。即对 $\mathbb E e^{-\mathrm i(xZ+yU)}$ 取实稳定逼近
$$
   a\det(H+x A+y B),\qquad H=H^{\mathsf T}\text{ 可逆},
                      \qquad A,B\succeq0.
$$
令
$$
     D=A^{1/2}H^{-1}A^{1/2},\qquad
     E=B^{1/2}H^{-1}B^{1/2},\qquad
     J=B^{1/2}H^{-1}A^{1/2}.
$$
则
$$
   \|D\|_{\rm F}+\|E\|_{\rm F}\lesssim1,\qquad
   \|D\|_{S_4}\lesssim\eta,\qquad \|J\|_{S_4}^2\lesssim\eta .
                                                                    \tag{2}
$$
前三项由原点导数，末项为所引文的 (2)。$\|J\|_{\rm F}^2$ 趋于 $\mathbb E Z U$。这里 $\|\cdot\|_{\rm F}$ 为 Frobenius 范数，$S_4$ 为四阶 Schatten 范数。

在 $Z$ 轴加实场 $t>0$。记
$$
  M(t)=J(I+t^2D^2)^{-1}J^{\mathsf T},\qquad
  N(t)=J\,tD(I+t^2D^2)^{-1}J^{\mathsf T}.
$$
$U$ 的带场方差是
$$
        \operatorname{tr}\!\left(E-t N(t)-\mathrm i t M(t)\right)^2
$$
的逼近极限，由同一 Schur 补公式。取实部，因 $M(t),N(t)$ 都是实对称，得到
$$
             \|M(t)\|_{\rm F}
                  \le t^{-1}\|E\|_{\rm F}+\|N(t)\|_{\rm F}+o(1).
                                                                    \tag{3}
$$
这里 $o(1)$ 针对固定图、固定 $t$ 的逼近极限，先取完任一有限组 $t$ 再换图。并不要求带场方差有统一的正下界。

取 $t_j=2^j/\eta$，$1\le j\le k$。在 $D$ 的特征基上，记特征值为 $\lambda_l$，$b_{jl}=t_j\lambda_l/(1+t_j^2\lambda_l^2)$，$R=J^{\mathsf T}J$。由 $\sup_l\sum_j b_{jl}^2\lesssim1$，
$$
     \sum_{j=1}^k \|N(t_j)\|_{\rm F}^2
       =\sum_{l,m} R_{lm}^2\sum_j b_{jl} b_{jm}
       \lesssim\|R\|_{\rm F}^2
       =\|J\|_{S_4}^4\lesssim\eta^2 .
$$
又 $\sum_j t_j^{-2}\le\eta^2$，$M(t_j)$ 半正定且按半正定序不增，故由 (3) 得 $\|M(t_k)\|_{\rm F}\lesssim\eta/\sqrt k$。以 $\Pi$ 表 $|D|\le 1/t_k$ 的谱投影，置 $J_0=J\Pi$、$J_1=J-J_0$。则
$$
  \boxed{\qquad
         \|J_0\|_{S_4}^2\lesssim\eta/\sqrt k,\qquad
         \operatorname{rank}J_1\lesssim 2^{4k},\qquad
         \|J\|_{\rm op}^2\lesssim\eta .
     \qquad}                                                       \tag{4}
$$
第一项用 $J_0J_0^{\mathsf T}\preceq 2M(t_k)$，第二项直接用 $\operatorname{tr}D^4$，最后一项来自 (2)。这就得到 $J/\sqrt\eta$ 的四次奇异值和的一致尾部。

## 有限秩只付一次

原二元配分的逼近在 $(\mathrm i x,\mathrm i y)$ 取值，先按原点归一，再除去两份单窗的对应值，得到
$$
     \det(I+x y F),\qquad
            F=R_D J^{\mathsf T} R_E J,\qquad
            R_D=(I+\mathrm i xD)^{-1},\quad
            R_E=(I+\mathrm i yE)^{-1}.
$$
两个 $R$ 都是收缩。置 $F_0=R_D J_0^{\mathsf T} R_E J_0$。由 (4) 及 Schatten Hölder，
$$
   \|F_0\|_{\rm F}\lesssim\eta/\sqrt k,\qquad
   \|F-F_0\|_{S_1}
         +\|J^{\mathsf T}J-J_0^{\mathsf T}J_0\|_{S_1}
                    \lesssim 2^{4k}\eta .
$$
$S_1$ 是迹范数。第二式将含 $J_1$ 的项各用秩乘算子范数。另有
$$
  \left|\operatorname{tr}(F_0-J_0^{\mathsf T}J_0)\right|
       \lesssim (|x|+|y|)\eta/\sqrt k ,
$$
因为依次去掉 $R_D,R_E$，差的二范数至多为 $|x|\|D\|_{\rm F},|y|\|E\|_{\rm F}$，剩余两枚 $J_0$ 各取四范数。

对任意复方阵 $L_0,L_1$，
$$
     \log|\det(I+L_0+L_1)|
       \le \Re\operatorname{tr}(L_0+L_1)
                       +C \|L_0\|_{\rm F}^2+C\|L_1\|_{S_1}.
$$
以 $L_0+L_1$ 的酉三角化取两者的对角元 $a,b$。当 $|b|\le1$，用 $\log|1+a+b|\le\Re(a+b)+|a+b|^2/2$；当 $|b|>1$，直接以 $2|a|+2|b|$ 上控减去线性项后的值。两种情形余项都至多 $C(|a|^2+|b|)$，在对角元求和即得。

用 $L_0=x y F_0$、$L_1=x y (F-F_0)$，故对数行列式至多为
$$
 x y\,\operatorname{tr}(J^{\mathsf T}J)
   +C |x y|\left(
      2^{4k}\eta+(|x|+|y|)\eta/\sqrt k
                                  +|x y|\eta^2/k\right).
$$
先送逼近参数，两个单窗对数矩母函数各用方差的次高斯上界，因沿非负窗有偶的磁根乘积。线性迹项与它们合并为完整的协方差二次型。取 $k=\max(1,\lfloor\log_2(1/\eta)/8\rfloor)$，在 (1) 的范围得所需结论。这个方法并未假设 $Z,U$ 取反号后仍有实根性质。
