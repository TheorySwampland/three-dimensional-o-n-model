# 两端实源的压强估计容许完整的双对数

这里检验[自由柱交比](../ising-ii/center.md)的一个可能捷径。能否只凭两端线性源的稳定性、反射正性、横核支配和角度代价，直接控制同一图上的混合压强？以下给出这组输入的反例。它在所有相对角上都满足面积除以距离的代价，包括正反相对的两端。实场纵向混合导数在同强处也能在对数长度的区间内持续达到这一量级。

## 所保留的性质

固定整数 $N\ge 3$，令充分大的偶数 $n$ 趋于无穷，记 $S=n^2$，$D=S/n=n$。存在两组各 $S$ 个单位球面自旋的联合概率，记两组自旋和为 $U,V$，有下列性质。

* 联合律在共同的 $O(N)$ 作用及两组互换下不变。按组间互换反射正，即任意一组上的有界复函数 $g$ 与另一组上同一函数的复共轭的乘积均值非负。
* 对实向量 $u,v$，记
  $$
      Z(u,v)=\mathbb E e^{u\cdot U+v\cdot V},\qquad
      P(t,s,d)=\log Z(u,v),\qquad
      t=|u|,\quad s=|v|,\quad d=\frac{u\cdot v}{ts}.
  $$
  没有某侧场时省去 $d$。配分有关于两平方模和内积的非负系数展开。在任一共同坐标平面，令 $p_1,q_1$ 是 $u$ 的两个坐标按 $u_1\pm\mathrm i u_2$ 形成的两个数，$p_2,q_2$ 对 $v$ 同样定义。四荷配分有非负系数的平衡稳定多项式逼近，即每个单项式的 $p$ 总次数与 $q$ 总次数相同，且四个变量实部全正时多项式非零。逼近在任意复紧集上一致。故也满足[两种荷的二阶符号](../center-plane/charge.md#全图的二阶符号)。
* 若 $Y$ 是正交于 $u,v$ 的单位向量，$K=\mathbb E_{u,v}[(Y\cdot U)(Y\cdot V)]$，则
  $$
   \|\operatorname{Cov}_{u,v}(U,V)\|_{\rm op}\le K,\qquad
                P_d=ts K\ge0 .                                       \tag{1}
  $$
  各角核 $e^P$ 及其所有非零阶导数在 $d\ge-1$ 上正且对数凹，按零导数另计。对 $t,s>0$ 有
  $$
    \begin{aligned}
     0\le P(t,s,1)-P(t,s,d)&\le C D(1-d) &&(-1\le d\le1),\\
     0\le P(t,s,\cosh\theta)-P(t,s,1)&\le C D\theta^2 &&(\theta\in\mathbb R).
    \end{aligned}                                                     \tag{2}
  $$
  设 $T(t,s)=P_d(t,s,1)$，则
  $$
  |ts P_{ts}(t,s,1)|\le T(t,s)
     \le \min\left(St,Ss,\frac{C D}{\sqrt{(1+t)(1+s)}}\right).         \tag{3}
  $$

然而在弱场方形本身已有
$$
 \boxed{\quad
     P(1,1,1)-P(1,0)-P(0,1)+P(0,0)\ \asymp\ D\log^2 n.
 \quad}                                                               \tag{4}
$$
按 (2)，将第一项改成任意相对角，甚至改成 $P(1,1,-1)$，量级都不变。还有一段对数长度至少 $c\log n$ 的区间 $I_n\subset[1/n,1]$，满足
$$
             t^2 P_{ts}(t,t,1)\ge c D\qquad(t\in I_n).              \tag{5}
$$
因而[同强处判据](symmetric.md)中的小量也不能单凭这些端源性质逐长度推出。

本例只给两张端面的概率，**没有**同一个柱转移对不同长度的相容性，没有要求内层为最近邻球面模型，也没有对任意逐点不等的端场声称以上性质。这里的 (3) 是强场段的端面和上界，不含[实际柱上 (7)](../ising-ii/cavity.md#强场端点的额外衰减)中强场因子再乘实际横核的逐对加强。反例不否定真实自由柱交比的无对数猜想。

## 单个因子来自正概率

先固定 $0<\epsilon\le1/4$。在 $\mathbb R^N$ 单位球上取概率密度 $\rho(x)=C_{N,k}(1-|x|^2)^k$，球外为零，取整数 $k=\lceil 64/\epsilon\rceil$。记 $\chi_k(u)=\int e^{u\cdot x}\rho(x)\,dx$。令 $C_N=2N+N^2$，取
$$
          c=\frac{\epsilon}{4 C_N k},\qquad a=\epsilon c .
$$
对两份变量 $x,y$ 取密度
$$
 \left[1+a(\Delta_x+\Delta_y)+2c\nabla_x\cdot\nabla_y
                         +c^2\Delta_x\Delta_y\right]\rho(x)\rho(y).
                                                                         \tag{6}
$$
积分为一。为证非负，在球内部记
$$
       v_x=\sqrt c\,|\nabla\log\rho(x)|,\qquad d_x=c\Delta\rho(x)/\rho(x).
$$
因为 $1/(1-|x|^2)\le1+|\nabla\log\rho(x)|/(2k)$，直接微分再用 Young 不等式得
$$
 d_x=(1-1/k)v_x^2-\frac{2kNc}{1-|x|^2}
              \ge (1-2/k)v_x^2-C_N ck .
$$
记 $\delta=1-2/k$，将 (6) 除以 $\rho(x)\rho(y)$，结果至少为
$$
 \begin{aligned}
  1-\epsilon^2+(\epsilon+d_x)(\epsilon+d_y)-2v_xv_y
    &\ge 1-\epsilon^2+(\epsilon/2+\delta v_xv_y)^2-2v_xv_y\\
    &\ge 1-\epsilon^2-\delta^{-2}+\epsilon/\delta>0 .
 \end{aligned}
$$
最后一步可用 $\delta^{-2}-1\le 8/k$。另一方面，同一密度比恰等于
$$
       1-\epsilon^2+(\epsilon+d_x)(\epsilon+d_y)
                      +2c\nabla\log\rho(x)\cdot\nabla\log\rho(y).
$$
这是正半定核，所以 (6) 还给出反射正性。

分部积分得矩母函数
$$
   \chi_k(u)\chi_k(v)
      [1+a(|u|^2+|v|^2)+2c\,u\cdot v+c^2 |u|^2|v|^2] .
$$
取 $r>0$，将读数换成 $rx,ry$。惟一的混合因子于是为
$$
   F_\lambda(t,s,d)=1+\epsilon\lambda(t^2+s^2)
                         +2\lambda tsd+\lambda^2t^2s^2,\qquad
                     \lambda=cr^2 .                                 \tag{7}
$$
固定正 $t,s$ 时关于 $d$ 的唯一零点严格小于 $-1$。任意有限乘积及其非零阶导数的对数凹性便由 Rolle 定理得到。

## 稳定性与混合协方差

$\rho$ 是 $\mathbb R^{N+2k+2}$ 中均匀单位球面点的前 $N$ 个坐标的密度，故 $\chi_k(r u)$ 的级数为
$$
           \sum_{j\ge0}\frac{(r^2 p_1 q_1/4)^j}{j!\,(N/2+k+1)_j}.
$$
括号下标表示上升阶乘。用
$\sum_{j=0}^m \binom mj (r^2p_1q_1/(4m))^j/(N/2+k+1)_j$
逼近。它关于 $p_1 q_1$ 的零点全在负轴，因为作负的线性换元后是参数 $N/2+k$ 的 Laguerre 多项式，正交权 $x^{N/2+k}e^{-x}$ 在正半轴严格正。紧集收敛由原级数支配。另一侧同理。

取复矩阵
$$
    B=\begin{pmatrix}\sqrt\epsilon&1\\ e^{\mathrm i\phi}&\sqrt\epsilon\end{pmatrix},
                      \qquad \cos\phi=\epsilon/2 .
$$
则 $|\det B|=1$。令 $p,q$ 也表示两组对角矩阵。由于 $2u\cdot v=p_1q_2+p_2q_1$，(7) 恰等于 $\det(I+\lambda p B q B^*)$。若四变量实部全正，$p^{-1}+\lambda B q B^*$ 的 Hermite 部正定。所有因子相乘便有声称的稳定逼近。

再在任意实维空间中验证 (1)。置 $x=\sqrt\lambda\,u,y=\sqrt\lambda\,v$，这里 $x,y$ 只用于代数计算。令
$$
   J=(x\ \ y),\quad
   A=\begin{pmatrix}
          \epsilon+|y|^2&\epsilon^2-1-2x\cdot y\\
          1&\epsilon+|x|^2
      \end{pmatrix}.
$$
有 $\det A=F_\lambda$，直接对 (7) 求混合导数给
$$
       \partial_u\partial_v\log F_\lambda
        =\frac{2\lambda}{F_\lambda}
                \left(I-\frac{2}{F_\lambda}J A J^{\mathsf T}\right).
$$
记 $\operatorname{Sym} M=(M+M^{\mathsf T})/2$。因为
$$
 F_\lambda\operatorname{Sym} A^{-1}-J^{\mathsf T}J
      =\begin{pmatrix}\epsilon&-\epsilon^2/2\\-\epsilon^2/2&\epsilon\end{pmatrix}
      \succeq0 ,
$$
左右分别乘 $A^{\mathsf T}, A$，可见上式括号内的算子范数至多一。它在 $Y$ 方向恰为恒等。单侧的 $\chi_k$ 因子不参与混合微分。独立相加的读数在倾斜后仍独立，故对乘积可用三角不等式得到 (1)。

## 各尺度相乘

对给定的 $n$，取
$$
 \epsilon=n^{-1/16},\qquad
 \lambda_j=\exp(j/n),\qquad
                   \tfrac14 n\log n\le j\le\tfrac12 n\log n ,
$$
$j$ 取整数。独立抽各个 (6) 的样本，用 $r_j=\sqrt{\lambda_j/c}$ 放大后求和。由于 $c\asymp_N\epsilon^2$，有 $\sum_j r_j=O_N(n^{1+1/4+1/16})=o(S)$。这些读数可严格实现为上述 $S$ 个单位自旋的和。给每个 $j$ 取最小的不小于 $r_j$ 的正偶数 $m_j$，在左边放 $m_j/2$ 对单位向量
$$
          w_j\pm\sqrt{1-|w_j|^2}\,\xi,\qquad w_j=r_j x_j/m_j ,
$$
其中每对各自取独立的垂直于 $w_j$ 的均匀单位方向 $\xi$。零向量的情形用整个球面均匀方向。余下点按相反向量成对填充。右边以 $y_j$ 作同样处理。给定所有 $x_j,y_j$ 后两边独立使用同一个概率核，故全体自旋仍有反射正性和旋转不变性。

令 $z_j=j/n+\log(ts)$，在第 $j$ 个因子上有
$$
  T_j=\frac{2\lambda_j ts}{F_{\lambda_j}(t,s,1)}
       \le \frac{1}{1+\cosh z_j+\epsilon}.
$$
因此 $\sum_j T_j\le C n$。当 $t\ge1$ 时，另有
$$
   T_j\le\frac{2e^{z_j}}{\epsilon\lambda_j t^2+e^{2z_j}}
               \le\frac1{t\sqrt{\epsilon\lambda_j}} .
$$
按几何级数求和，$\sum_j T_j\le C n/t$，亦有右端相应的界。这些界蕴含 (3) 中带平方根的上界。$St,Ss$ 两项可用 (7) 直接算得的 $T_j\le t\partial_t\log F_{\lambda_j}(t,s,1)$、单侧因子导数非负及 $|U|\le S$，另一侧相同。

对 $d\in[0,1]$，由 $T_j\le1/2$ 得
$-\log(1-(1-d)T_j)\le2(1-d)T_j$。对 $-1\le d\le0$，上界为
$$
            \log\left(1+\frac{2}{\cosh z_j-1+\epsilon}\right).
$$
这个偶函数随 $|z_j|$ 递减，在全实轴上的积分一致有界，因为零附近只需可积的对数奇点，远处有指数尾。步长 $1/n$ 的求和至多为 $n$ 倍积分再加两倍最大值，后者为 $O(\log n)$。这证明包含反向在内的 (2) 第一式。第二式在 $|\theta|\le1$ 用 $\log(1+(\cosh\theta-1)T_j)\le C\theta^2 T_j$。其余情形逐项用 $\log(1+2e^{|\theta|-|z_j|})$，在 $|z_j|\le|\theta|$ 内外分开求和即可。

最后 (4) 的每因子比为
$$
 \frac{1+2(\epsilon+1)\lambda_j+\lambda_j^2}
                       {(1+\epsilon\lambda_j)^2}\asymp\epsilon^{-2}.
$$
因子数与 $n\log n$ 同阶，即得 (4)。在 $t=s$，每因子的 $t^2 P_{ts}$ 都非负，由反射正性施于同样的两端指数倾斜即可。若 $|\log(\lambda_j t^2)|\le1$，其值还有一致正下界。事实上把两强度同乘 $\sqrt{\lambda_j}$ 后只须在固定紧区间计算。$\epsilon=0$ 时对 $\log F$ 的相应读数恰是 $2e^{z_j}/(1+e^{z_j})^2$，故 $\epsilon$ 充分小时由连续性得证。取
$$
    \tfrac14\log n+1\le -2\log t\le\tfrac12\log n-1 ,
$$
至少 $n$ 个整数 $j$ 满足该条件，得到 (5)。
