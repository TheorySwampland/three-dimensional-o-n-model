# 两窗第一零点的幂界

**研究推导，待复核。** 对[反向实场的第一零点](../axispair/angle.md)给出幂次版本。在实角接近 $\pi$ 处比较**角导数**。为使小误差在此处仍可使用，先把两枚同形增量写入一个两变量实稳定多项式的行列式。只需在两个正实参数上估计一份交叉矩阵的四次迹。

## 结论

取任意有限零场铁磁单位球面图，整数 $N\ge2$，允许各点确定不同半径。$X,Y$ 为两根正交实轴，$z=X+\mathrm iY$。沿用[不同磁窗](../axispair/angle.md#结论)的记号，对非负窗 $f,w$ 写
$$
 \begin{aligned}
   Z(p,q)&=\langle e^{z_p+\bar z_q}\rangle,\qquad
        G(f,w)=\langle z_f\bar z_w\rangle=L>0,\qquad V_f=G(f,f),\\
   B(f,g;h,k)&=\tfrac12\{G(f,h)G(g,k)+G(f,k)G(g,h)
                                 -\langle z_f z_g\bar z_h\bar z_k\rangle\},\\
   M&=B(f,f;w,w),\quad D_f=B(f,f;f,f),\quad
   R_f=B(f,f;f,w),\quad R_w=B(f,w;w,w),\\
   E&=\sqrt{D_f}\,R_w/L^3 .
 \end{aligned}
$$
设 $\omega$ 为 $\Psi(u)=Z(uf/L,w)$ 的最大根模倒数，空表取零。存在绝对常数 $C$ 使
$$
 \boxed{\qquad
          0\le M/L^2\le\omega\le C E^{1/16},\qquad
     0\le 1-\frac{\langle z_f^j\bar z_w^j\rangle}{j!\,L^j}
        \le C\binom j2 E^{1/16}\quad (j\ge2).
       \qquad}                                                      \tag{1}
$$
两窗可交换。第二式及前两个不等号由[无碰撞概率](../duplicate/interpolate.md#同一对窗的无碰撞概率)得到。结论适用于固定支撑窗的局部极限。在三维周期端点，代入[空间平均](../axispair/scale.md#不用-w-的平均界)即把该处 (2) 的上界改为 $C j^2 E_{r,s}^{1/16}$，用幂函数的凹性即可。这里未假设正交实轴的负关联。

## 实角代价的一阶界

先在任意两组非负场腿 $a,b$ 上写
$$
  D(\vartheta)=
    -\log\frac{\langle e^{X_a+\cos\vartheta\,X_b+\sin\vartheta\,Y_b}\rangle}
                       {\langle e^{X_a+X_b}\rangle},
                 \qquad V=D''(0).
$$
有
$$
          D'(\vartheta)\le C V\qquad (\pi/2\le\vartheta\le\pi).
                                                                    \tag{2}
$$
只转动 $b$ 的腿，允许同点另有 $a$ 腿。

给定平面外的全部分量，记含真实半径的条件圆周图的量为 $D_\lambda,V_\lambda$。对任意角 $x,y$，由[两份角的平方和 (2)–(3)](../../walsh/finite/opposite.md#任意相位)，取其中 $B=(x+y)/2$，$C=(x-y)/2$，得到
$$
        D_\lambda(x+y)+D_\lambda(x-y)
                              \le2D_\lambda(x)+2D_\lambda(y).
$$
故 $D_\lambda''(x)\le V_\lambda$，$D_\lambda'(\vartheta)\le\vartheta V_\lambda$。以零角含场律的外部分量边缘 $\nu$ 混合，$e^{-D}=\int e^{-D_\lambda}\,d\nu$，$V=\int V_\lambda\,d\nu$。记 $d\nu_\vartheta=e^{D-D_\lambda}d\nu$，在 $\vartheta\ge\pi/2$ 到 $\pi$ 的范围由[两端角界 (4)](../../walsh/finite/opposite.md#两端全角范围)有
$$
   \int V_\lambda\,d\nu_\vartheta
    \le\int D_\lambda(\vartheta)\,d\nu_\vartheta
    \le D(\vartheta)\le\tfrac12\vartheta^2 V .
$$
中间一步是相对熵非负。对混合式求一次导数即得 (2)。这里没有直接对半径平均后的二阶导数作同一个断言。

## 平衡及一侧的根

若 $M=0$ 则 $\omega=0$。否则如[调整两窗单位](../axispair/angle.md#调整两窗单位)，用 $\alpha f,w/(\alpha L)$ 代替两窗，不改 $\Psi,E$。以下总用新单位
$$
       L=1,\qquad R_w=\sqrt{D_f}=\epsilon=\sqrt E,\qquad
                    R_f,\, |B(f,w;f,w)|\le\epsilon.
$$
设 $\epsilon$ 小于充分小的绝对常数，否则结论已由 $\omega\le1$ 给出。置
$$
             P(u,v)=\frac{Z(w+u f,w+v f)}{Z(w,w)}.
$$
由[正源上的乘积分解 (3)](../axispair/angle.md#正源上的乘积分解)，实 $u,v\ge0$ 时
$$
        0\le uv V_f+\log\Psi(u)+\log\Psi(v)-\log P(u,v)
                                  \le C\epsilon(1+u+v)^4 .         \tag{3}
$$

先说明在 $|u|\le s<1/\omega$ 有
$$
   \left|\log P(u,0)-\log\Psi(u)\right|
                       \le s\epsilon/(1-s\omega).
                                                                    \tag{4}
$$
这里和下文用[两种荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，常数项归一为一。$P(0,u)=P(u,0)$ 由换两轴符号和旋转对称。令 $F=\log Z$，对每个逼近，$F_{p_w}(b w+u f,w)$ 关于 $u$ 是常数加非负留数的简单分式，极点均在负实轴，见[一元留数](../frame/slope.md#一元留数的两次用法)。$Z(b w+u f,w)$ 在 $u$ 上的最大倒根不超过 $b=0$ 时，用[各次幂和单调](../frame/slope.md#保留最大倒根)。故该对数导数在 $u$ 与零处的差至多
$$
               \frac{s}{1-s\omega_n}\,[-F_{p_w p_f}(b w,w)]
$$
的模，$\omega_n$ 为逼近时 $b=0$ 的最大倒根。右侧非负，方括号关于 $b\ge0$ 不增，零处趋于 $R_w$。从 $b=0$ 积至一，$\omega_n\to\omega$ 由紧集收敛和 Hurwitz 即得 (4)。

## 在两个正实点读出矩阵代价

每个逼近中 $P(u,-v)$ 是实稳定的二变量多项式。事实上第一组源在上半平面、第二组源在下半平面时不为零，这是两种源的齐次配平和稳定性，实边界值用特化。由[三元确定行列式表示](../fock/pencil.md#两块的谱)，存在实对称可逆 $H$ 和实矩阵 $U,V$ 使
$$
   P(u,v)=\det(I+u H U U^\top-v H V V^\top)
     =\det\begin{pmatrix} I+u B&-v A\\ u A^\top&I+v C\end{pmatrix},
                                                                    \tag{5}
$$
其中 $B=U^\top H U$，$C=-V^\top H V$，$A=U^\top H V$。这里 $B,C$ 只表矩阵。具体地，将 $P(u,-v)$ 齐次化，取 $(u,v)=(1,1)$ 的最高项方向，行列式中 $u,v$ 的系数半正定且和正定。最高齐次部分是实稳定齐次式，正象限不消失，故可取此方向。常数阵因 $P(0,0)=1$ 可逆，以其逆为 $H$。末步用 Sylvester 恒等式。由 $P(u,0),P(0,v)$ 只有负实根及上节的比较，
$$
                       0\preceq B,C\preceq\omega_n I .
$$

写 $B_t=(I+tB)^{-1}$，$C_t=(I+tC)^{-1}$。取 $t=1,2$，由 (3) 及单侧式的非负实版本 $0\le\log\Psi(t)-\log P(t,0)\le t\epsilon$，对充分靠后的逼近有
$$
   \left|V_f-t^{-2}\sum_j\log(1+t^2 a_j(t))\right|\le C_1\epsilon ,
        \qquad a_j(t)=s_j(B_t^{1/2} A C_t^{1/2})^2,                 \tag{6}
$$
$s_j$ 为降序奇异值。这是 (5) 的 Schur 补。此处 $V_f$ 可用原图值，取近似只涉及固定的两个点。

以下三个量均为 $O(\epsilon)$，
$$
 \boxed{\quad
        \operatorname{tr}(A^\top A)^2,\qquad
        \operatorname{tr}(B A A^\top)+\operatorname{tr}(C A^\top A),
               \qquad |\operatorname{tr}(A^\top A)-V_f| .
         \quad}                                                     \tag{7}
$$
第一项指 $\operatorname{tr}[(A^\top A)^2]$。事实上 $a_j(t)$ 从 $0$ 到 $2$ 不增，因为矩阵在左右各乘收缩。比较 (6) 两式，
$$
 \sum_j\left[\log(1+a_j(2))-\tfrac14\log(1+4a_j(2))\right]
   +\sum_j\left[\log(1+a_j(1))-\log(1+a_j(2))\right]
                  \le 2C_1\epsilon.
$$
第一项的标量函数递增，在零附近可比于自变量平方。故每个 $a_j(2)$ 都小且 $\sum_j a_j(2)^2\lesssim\epsilon$。由 $\omega_n\le2$ 可取 $a_j(0)\le25a_j(2)$。于是第二项给 $\sum_j(a_j(1)-a_j(2))\lesssim\epsilon$。将 $B,C$ 分别对角化，此差是 $|A_{ij}|^2$ 乘
$$
       \frac1{(1+b_i)(1+c_j)}-\frac1{(1+2b_i)(1+2c_j)}
                    \asymp b_i+c_j
$$
之后求和，$b_i,c_j$ 表各自特征值。得到 (7) 中项。把 $t=1$ 的对数改成一次项，再将两个逆权去掉，代价均为 $O(\epsilon)$，给最后一项。这里不需要对 $V_f$ 取统一上界。

## 直到反向的相对估计

取 $s\ge1/2$，$d=1-s\omega>0$。若 $\epsilon (s/d)^4$ 小于固定常数，则所有实 $\vartheta$ 下，
$$
 \boxed{\quad
   \left|\log P(s e^{\mathrm i\vartheta},s e^{-\mathrm i\vartheta})
            -s^2V_f-2\log|\Psi(s e^{\mathrm i\vartheta})|\right|
                         \le C\epsilon(s/d)^4 .
       \quad}                                                      \tag{8}
$$
左边的 $P$ 是实际实场配分比。置 $u=s e^{\mathrm i\vartheta}, v=\bar u$，在逼近中两逆权算子范数至多 $2/d$。余下行列式为 $\det(I+W)$，$W=s^2 C_v A^\top B_u A$。由 (7) 及 Schatten 的 Hölder，
$$
          \|W\|_{\rm HS}^2\le C s^4 d^{-4}\epsilon .
$$
因此 $\log|\det(I+W)|$ 与 $\Re\operatorname{tr}W$ 相差至多 $C\|W\|_{\rm HS}^2$。对角化两份权，利用
$$
    |(1+u b_i)^{-1}(1+v c_j)^{-1}-1|
                                   \lesssim s d^{-2}(b_i+c_j)
$$
和 (7)，有 $|\operatorname{tr}W-s^2 V_f|\lesssim \epsilon(s^2+s^3 d^{-2})$。合并 (4) 并取逼近极限即得 (8)。

## 在角宽为倒根量级处取差

令 $r=1/\omega\ge1$。假设 $\epsilon r^8$ 小于一个稍后选定的绝对正数。取小固定 $\alpha>0$，
$$
             d=\alpha/r,\qquad s=r(1-d).
$$
令 $D$ 取 (2) 中的两组场腿 $2w,2s f$。此时 $V\lesssim r$。确实由[实角和虚角的共同二次型 (1)](../../../../phase-diagram/work/rootwave/phasefield.md#结论)，
$$
       V/2\le\log P(s e,s/e)-\log P(s,s)
                         \lesssim r+\epsilon(1+r)^4 .
$$
最后一步用 (3) 及 $0\le\log\Psi(x)\le x$ 对 $x\ge0$ 成立，两处 $s^2 V_f$ 相消。因此 (2) 给
$$
                D(\pi)-D(\pi-d)\le C_2 r d=C_2\alpha .
$$
另一方面，$\Psi$ 的倒根均非负，故
$$
  2\log|\Psi(-s e^{-\mathrm i d})|-2\log\Psi(-s)
       \ \ge\ \log\left(1+\frac{2(1-d)(1-\cos d)}{d^2}\right)
       \ \ge c_3>0 .
$$
右端只用最大倒根，余下的每份及可能的一次指数都贡献非负量。由 (8)，左端与 $D(\pi)-D(\pi-d)$ 之差至多 $C_4\epsilon r^8/\alpha^4$。先令 $\alpha$ 小到 $C_2\alpha<c_3/3$，再令 $\epsilon r^8$ 小到误差低于 $c_3/3$，即有矛盾。这证明 $\epsilon r^8\gtrsim1$，恢复 $E=\epsilon^2$ 得 (1)。
