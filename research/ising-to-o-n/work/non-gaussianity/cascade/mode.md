# 热迹控制周期零模与两种压强

**研究推导，待复核。** 在三维最近邻零场铁磁球面中，对每个固定 $2\le N<\infty$，周期热迹上界把红外估计补到普通磁化的零动量。理由是相隔半个周期的两个整面只有有限的信息，而一个过大的零模会让它们读到同一份连续方向。由此得到普通压强 $6/5$ 次幂和无迹二次压强 $3/2$ 次幂的上界，再与磁四阶亏损及[薄层场](plate.md)比较。热迹条件尚未证明。

## 周期零模

固定 $\beta>0$，偶周期边长 $L$ 为二的幂。$G_L(i)=\langle s_0^1s_i^1\rangle_L$，$\chi_L=\sum_i G_L(i)$。用[层转移](thermal.md#周期内许多真实条带)的记号，取横向周期 $L,L$，沿第一坐标作转移，首值已归一。令 $H_L=\log\operatorname{Tr}T^{L/2}$。则
$$
            \boxed{\qquad
                   \chi_L\lesssim_{\beta,N}
                           L^2\exp\!\left(\frac{4H_L}{N-1}\right).
                       \qquad}                                     \tag{1}
$$
这一项只用单个周期。

取整面磁化 $M_j=L^{-2}\sum_{x_1=j}s_x$ 及全体积磁化 $M=L^{-1}\sum_j M_j$，均为实向量。[周期高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)在非零动量给
$$
               \widehat G_L(k)\le [\beta\widehat{(-\Delta)}(k)]^{-1}.
$$
因此
$$
   \mathbb E_L|M_0-M_{L/2}|^2
     \le C_{\beta,N}L^{-3}
          \sum_{a=1}^{L-1}\sin^{-2}(\pi a/L)\lesssim L^{-1}.
$$
置 $\sigma^2=\mathbb E_L|M_0|^2$，有 $\sigma^2\ge\mathbb E_L|M|^2=N\chi_L/L^3$。又 $\mathbb E_L|M_0|^4\lesssim_N\sigma^4$，由[实轴 Lee–Yang](../../continuity/cone-source.md#实铁磁图)取各轴同窗即得，亦可用下文的四阶式。故有固定正概率 $|M_0|\ge \sigma/2$。取充分大常数 $C$，则再要求 $|M_0-M_{L/2}|\le C/\sqrt L$ 时，余下概率仍有固定正下界。

若 $\sigma\sqrt L\le4C$，(1) 已成立。否则在该事件上，两面磁化的单位方向距离至多 $4C/(\sigma\sqrt L)$。两份整面联合密度正比于 $T^{L/2}(u,v)^2$。由 Cauchy，
$$
               T^{L/2}(u,v)^2\le T^{L/2}(u,u)T^{L/2}(v,v).
$$
故联合律相对于两个独立的半长周期面边缘，密度至多 $\exp(2H_L)$。独立律下两份面磁化的方向独立均匀，零向量事件由有限图绝对连续性为零。球冠概率给
$$
            1\lesssim \exp(2H_L)(\sigma\sqrt L)^{-(N-1)} .
$$
合并得到 (1)。这里须有连续的颜色方向，不能将这一条零模论证直接用于二值自旋。

## 齐次压强

下文只假设在二次幂立方体上有
$$
           H_L\lesssim1,\qquad
       \log Z_{L,L,L}^{\rm phys}-L^3 p_\infty\lesssim1,              \tag{2}
$$
$Z^{\rm phys}$ 是未作首值归一的周期配分，$p_\infty$ 是每点热力学零场压强。[完整热迹条件](thermal.md#稀疏网格和一座立方体)蕴含 (2)。事实上把三个边长逐一从 $L$ 翻到 $2L$，沿正在改变的方向取转移，每步每点压强的下降至多为 $C/L^3$。再按二进尺度求和即可。反之，(2) 中第二项在同一尺度控制 $\log\operatorname{Tr}T^L$，而第一项也可用边长 $L/2$ 的立方体第二项控制。具体地 $H_L$ 除以 $(L/2)L^2$ 等于 $L/2,L,L$ 的每点压强减去同一截面上长度无穷时的每点压强，后者至少为 $p_\infty$，前者至多为 $L/2$ 立方体的每点压强，均由正转移。

设 $X_i=s_i^1$，$q_i=s_i^{\mathsf T}D_0s_i$，$D_0$ 固定实对称无迹。分别记相应的齐次场每点压强增量为 $P_X,P_q$，用[齐次扰动定义](../frequency/pressure.md)。则
$$
       \boxed{\qquad
        P_X(h)\lesssim |h|^{6/5},\qquad
        P_q(h)\lesssim |h|^{3/2},\qquad
                 |P'_{q,\pm}(h)|\lesssim |h|^{1/2}.
                   \qquad}                                        \tag{3}
$$
只需 $h$ 充分小。两种齐次场都只改变单点权，沿各轴转移仍正半定，故有场热力学压强至多为边长 $L$ 的有场周期每点压强。按 (2)，只须在这个环面上控制所加场矩母函数的对数，再加常数并除以 $L^3$。

对普通场，Lee–Yang 给
$$
              \log\mathbb E_L e^{h\sum X_i}
                        \le h^2 L^3\chi_L/2\lesssim h^2 L^5 .
$$
取二次幂 $L\asymp |h|^{-2/5}$。对无迹二次场，由 (1)、非零模红外估计和 Parseval，
$$
         \sum_i G_L(i)^2
                =L^{-3}\sum_k|\widehat G_L(k)|^2\lesssim L.
$$
其中非零频率写成 $2\pi a/L$，用 $a$ 的最小模代表，所需的是三维 $\sum_{a\ne0}|a|^{-4}<\infty$。由[有限图二次型指数矩](../../large-charge/tensorpressure.md#任意有限分量的无迹二次场指数矩)，$\mathbb E_L\exp(c L^{-2}|\sum_i q_i|)\le2$，固定 $c>0$ 充分小。取 $L\asymp |h|^{-1/2}$，倍数小到 $|h| L^2\le c$，得第二项。导数上界由凸性及非负压强的割线得到。

## 单磁窗的四阶亏损

取[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的周期极限。以下只取充分大的 $R$，级数可删去有限首项。用固定非负非零光滑紧支形状或实心盒 $\phi$，置
$$
      W_R=R^{-5/2}\sum_i \phi(i/R) X_i,\qquad U_R=\mathbb E W_R^2,
                 \qquad d_R=1-\frac{\mathbb E W_R^4}{3U_R^2}.
$$
则 (2) 蕴含
$$
        \boxed{\qquad
              d_R\gtrsim_\phi U_R^{3/2}
                           \gtrsim_\phi (R g_R)^{3/2},\qquad
                     \sum_{j\ge1} U_{2^j}^{7/2}<\infty .
                     \qquad}                                       \tag{4}
$$
$g_R=\langle z_0\bar z_{Re_1}\rangle$。[盒内和与轴值](../../large-charge/tensorhardy.md#轴值和与盒内和)给出 $U_R\gtrsim Rg_R$，只须取窗内部一座正比例小盒。

对任意非负窗的单色方差一读数 $W$，记 $d=1-\mathbb E W^4/3$。有
$$
             t^2/2-d t^4/8
                   \le\log\mathbb E e^{tW}\le t^2/2 .               \tag{5}
$$
确实由[平面荷源的实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，矩母函数是 $\prod_j(1+a_j t^2)$、$a_j\ge0$ 的紧一致极限。可先在有限图对各点的反号荷场同取该窗一半，再令正场趋到非负场。两类总次数相等给偶次多项式，实稳定性给纯虚根。有限位置的热力学极限仍有同一逼近。对数在原点的二、四次系数给 $\sum a_j\to1/2,\ \sum a_j^2\to d/4$。用 $x-x^2/2\le\log(1+x)\le x$ 即得 (5)，且 $d\ge0$。

将 (5) 用于 $W_R/\sqrt{U_R}$。按[局部棋盘压入齐次场](../frequency/pressure.md#任意方向任意正强度)，先把窗放大为常数乘一座边长 $O(R)$ 的盒指示，矩母函数只增，因为各普通磁矩的逐项系数非负。于是对 $t>0$，
$$
             t^2/2-d_R t^4/8
                \lesssim R^3 P_X(C_\phi t R^{-5/2}/\sqrt{U_R})
                \lesssim_\phi t^{6/5} U_R^{-3/5}.
$$
$d_R$ 不能为零。取 $t=d_R^{-1/2}$ 得第一项。最后 $3d_R U_R^2$ 是[磁四阶累积量](../summable/window.md#三维体积磁窗的四阶累积量绝对可和)的绝对值，按二进尺度可和，得第二项。于是由[相对轴值](../../continuity/prediction.md#结论) $R g_R\lesssim r g_r$ 对 $R\ge r$，还有
$$
                   Rg_R=o\big((\log R)^{-2/7}\big).
$$
确实对 $j$ 从 $\lfloor(\log_2 R)/2\rfloor$ 到 $\lfloor\log_2 R\rfloor$，用相对轴值并取 (4) 的尾和即可。

## 与薄层场的比较

再取 $N=3,4$，沿用[薄层响应](plate.md#结论)的 $D$ 和二荷纪录，$D$ 为 $d_R$ 乘固定的块维数因子。若 (2) 成立而在这列有 $D\to0$，则对任意固定 $B>0$ 都有
$$
                \boxed{\qquad R b_R=o(D^B).\qquad}                  \tag{6}
$$
这里每固定一次 $B$，允许要求二荷纪录幂次充分接近一。具体固定 $0<\epsilon<1/4$，按 (3) 和[齐次振幅支配](field.md#齐次响应)，对 $\lambda=\lambda_v\ge D^{-A}$ 有
$$
        \frac{r_v}{b_R\lambda^{1-\epsilon}}
             \lesssim
            \frac{\sqrt{\lambda/(R^3 b_R)}}{b_R\lambda^{1-\epsilon}}
             \le (R b_R)^{-3/2}D^{A(1/2-\epsilon)} .
$$
取 $A$ 满足 $A(1/2-\epsilon)>3B/2$，再取[薄层判据](plate.md#结论)允许的纪录幂次。若有子列 $R b_R\ge c D^B$，上式在所需的全部厚度上同时趋零，与该判据矛盾。

(4) 和 (6) 都允许两种轴值在红外单位下趋零。它们未排除按磁化率重新定标之后的 Wick 极限。
