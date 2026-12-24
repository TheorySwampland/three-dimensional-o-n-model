# 二荷缝的交错和近窗比值

**研究推导，待复核。** 取[盒缝通量](../arrival/weight.md#结论)的三维最近邻零场单位球面铁磁，固定有限 $N\ge2$，偶周期磁化率端点 $\beta_*$ 的平移不变态。下文使用该页的割缝、极限与符号 $A(P,Q),B,K_*,d\omega$，不要求 W 或振幅下界。先给逐记录的代数式，再应用于近窗与远壳的比较。

## 额外一对反端的交错

暂取任意有限图的[实横场割缝](seamfield.md#平面副本与实高斯变量)，固定一份净二荷记录。取外侧非零非负窗 $G,T,J$，记
$$
          C(f,g,h)=B(f,g,h;J),\qquad
          b(t)=B(G+tT,G+tT),\qquad
          c(t)=C(G+tT,G+tT,G+tT).
$$
有逐项多项式不等式
$$
       \boxed{\qquad b(0)c(t)\ \ge_{\rm coeff}\ c(0)b(t).\qquad}  \tag{1}
$$
特别地
$$
       C(G,G,G)B(T,T)\le 3 B(G,G) C(T,T,G).
                                                                    \tag{2}
$$

事实上对固定缝标签取[双荷源 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)的多项式稳定逼近，正源代入 $\mathrm i u J$，负源代入 $-\mathrm i(G+tT)$，其余外侧标签用源微分预先固定。在 $\Im u<0,\Im t>0$ 时无零点。未给正实部的位置按连续性特化。按荷平衡，除去共同负号后前两项是
$$
               b(t)/2+u\,c(t)/6 ,
$$
此处两项先取相应的逼近。$b(t)$ 在上半平面无零点，实系数且系数非负，零点只能在负半轴。固定 $\Im t>0$，对 $u$ 取零点处的对数导数。逼近多项式的各个 $u$ 根都在闭上半平面，故该导数虚部非负。传到极限即得 $\Im(c(t)/b(t))\ge0$。

将 $b(t)=b(0)(1+\lambda t)(1+\mu t)$，$\lambda,\mu>0$。上述虚部符号在实极点附近排除高阶极点并要求留数非正，在无穷远要求一次项非负。故有
$$
     \frac{c(t)}{b(t)}
        =\alpha+\gamma t+
              \frac{\rho t}{1+\lambda t}
                   +\frac{\sigma t}{1+\mu t},
            \qquad \alpha,\gamma,\rho,\sigma\ge0 .
$$
重根时可去掉一个分式。乘回 $b(t)$ 即证 (1)，亦即用根交错保留二阶系数。各个不带除法的比较可传到热力学极限。

## 对近壳比值的估计

回到盒缝。取 $U=v_r,\ W=v_s,\ D=W-U$，$r\le s$，$H$ 为支在盒外且在 $|x|\le r/100$、高度至多 $C r^{-2}$ 的非负窗。$P$ 为任意内侧格点概率，$Q$ 为内侧高度至多 $C r^{-3}$ 的概率。记
$$
    A=A(P,Q),\quad J=r^{-2}\mathbf1_{\{r/2\le|x|\le2r\}},\quad
    G=H+J,\quad K_*=r^{-1} C(H,J,J),\quad
    K_T=r^{-1} C(T,T,G).
$$
对 $T=W$ 及 $T=W+U$ 都有
$$
     \boxed{\qquad
          K_* B(T,T)\le K_T B(G,G),\qquad
                       \int A K_T\,d\omega\lesssim1 .
            \qquad}                                                 \tag{3}
$$
确实 $3 C(H,J,J)\le C(G,G,G)$，故 (2) 即给第一式。第二式粘回全图是 $r^{-1}\langle z_P z_Q z_J\bar z_T^2\bar z_G\rangle$。两枚内端接 $G$ 或 $T$ 的二点至多常数，$J$ 接 $G$ 或 $T$ 的二点至多 $Cr$，这里 $s$ 只要求不小于 $r$。由[逐行同号比较](planar.md#每条腿的对数费用)即得。

令 $X=B(D,D)_+$。有
$$
   \boxed{\quad
        \int A X
             \sqrt{\frac{B(H,H)}{B(G,G)}}\,d\omega
                          \lesssim \sqrt{\mathcal E(r,s)} .
         \quad}                                                     \tag{4}
$$
确实 $X\le B(W+U,W+U)$，且 $B(H,H)X\le B(H,D)^2$，第二式由[二荷锥](seamfield.md#每张缝的二荷锥)。将这两式相乘并用 (3)，得到
$$
          X^2\frac{B(H,H)}{B(G,G)}
                      \le\frac{B(H,D)^2}{K_*}\,K_{W+U}.
$$
积分后用 Cauchy、[盒缝通量 (2)](../arrival/weight.md#结论)和 (3) 即证。极限中比值的 $0/0$ 取零。若 $K_*=0$，通量界使 $B(H,D)=0$ 在 $A\,d\omega$ 意义下几乎处处成立，左侧也为零。

还有一种只含一枚近窗的版本。在 $B(W,W)>0$ 上记
$$
                     y(f)=B(f,W)/B(W,W).
$$
则
$$
   \boxed{\quad
        \int_{\{y(U)\le1/4\}} A B(W,W)
                      \frac{y(H)}{y(H)+y(J)}\,d\omega
                             \lesssim\sqrt{\mathcal E(r,s)} .
         \quad}                                                     \tag{5}
$$
由二荷锥，$y(f)y(g)-B(f,g)/B(W,W)$ 为半正定型，非负窗 $f$ 的对角至多 $y(f)^2$。于是 $B(H,U)\le2y(H)y(U)B(W,W)$。在所取事件上有 $B(H,D)\ge B(H,W)/2$。又由 (3) 及 $B(G,G)\le y(G)^2 B(W,W)$ 得 $K_*\le K_W y(G)^2$。故所积函数除去 $A$ 后至多 $2\sqrt{K_W B(H,D)^2/K_*}$。同上积分即得。

(4) 允许无损去掉额外一对腿，代价是近窗二荷比值的平方根。(5) 表明若远壳自配远大于远近混配，则再往内的近窗与远壳混配必须相对小。两式尚未排除所有近窗在同一份记录上都很小。
