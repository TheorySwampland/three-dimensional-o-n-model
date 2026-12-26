# 同组及跨组接触的共同标量检验

**研究推导，待复核。** 取[单腿变换](oneleg.md)的三维临界自由 XY 极限，$q$ 是该文的概率窗。置
$$
    p=q*\check q,\qquad d_h=\int p_h G=G(q_h,q_h)\asymp a_h,
            \qquad P_h=p_h/d_h .
$$
按某一给定子列取跨组的 $V$，同组用全列的 $B$。以下把中心固定在零，$B(F,H)$ 是同组接触在零点的其余两腿，$T,c$ 是 $V$ 的[后续接触和标量 (4)](oneleg.md#单腿与两处接触)。

## 结论

可再取一列使 $B(P_h,\cdot)$ 有局部弱极限 $b$。对非负连续紧支窗 $F,H$ 有
$$
  \boxed{\quad
      0\le b\le2T,\qquad
      (B(F,H)+V(F,H))^2
          \le 2[b(H)+T(H)]\,\mathcal A(F,\delta_0;F,H) .
           \quad}                                                   \tag{1}
$$
特别地 $c=0$ 已经推出 $B=V=0$，而且在所选的列上
$$
                \mathcal A(q_h,q_h;q_h,q_h)=o(a_h^3).               \tag{2}
$$
因此若[小相反势下的三次幂比较](sign.md#结论)在趋零半径上达到同阶，则所取的某份 $V$ 必有 $c>0$，从而 $T\ge cG$ 且 $V(dy,dz)\ge c G(y)G(z)\,dy\,dz$。下文没有排除这个正标量。

## 固定中心

$\mathcal A$ 共同平移不变且局部有限。固定一枚位置为 $\delta_0$ 的读法是用这枚位置及另三枚相对位移作坐标，去掉第一坐标的 Lebesgue 因子。等价地，可先在该位置用任意光滑概率核趋向零，余下三窗固定连续紧支。对[两对半正定性](cross.md#两个重叠可单独读取)也可如此取极限。

由[同组接触的唯一性](diagonal.md#证明)和 $V$ 的定义，
$$
  \mathcal A(P_h,\delta_0;F,H)\longrightarrow B(F,H),\qquad
  \mathcal A(F,\delta_0;P_h,H)\longrightarrow V(F,H).
                                                                    \tag{3}
$$
确实把一对 $q_h$ 的一个位置平移到零，另一个位置的权就是 $p_h$。两枚固定连续窗的同时微移误差按一致连续性及[近对估计](sign.md#结论)消失。对同组接触，从中心平均到固定中心也只须用同一连续性。先在小球内作连续平均，平移后把 $F,H$ 恢复即可。因而同组接触下界可写为
$$
 \mathcal A(f,g;F,H)\ge
   \tfrac12\int [f(x)(Gg)(x)+g(x)(Gf)(x)]
                       B(F(x+\cdot),H(x+\cdot))\,dx .               \tag{4}
$$

## 从同组的三位置到跨组的两位置

在 (4) 使用 $\mathcal A(q_h,F;q_h,H)$，右边只保留含 $q_h(x)GF(x)$ 的一项。先用使 $GF$ 有固定正下界的宽窗，$H$ 也在稍大盒上取正下界。由左边除以 $d_h$ 后局部有界，可知 $B(P_h,\cdot)$ 的质量在各紧区有界。事实上平移平均 $\int q_h(x)q_h(x+y)dx=p_h(y)$。因此可取 $b$ 如上，且对任意固定的 $F,H$，可把 $GF(x)$ 与 $H(x+\cdot)$ 换成其零点值及原窗，付 $o(1)$。得
$$
                V(F,H)\ge\tfrac12 (GF)(0)b(H).
$$
再以 $P_r$ 作为 $F$，$r\to0$，由[单腿接触 (2)](oneleg.md#单腿与两处接触)即得 $T\ge b/2$。

## 许多不同宽度的同心窗

在上述子列上取 $P^{(n)}=n^{-1}\sum_{i=1}^n P_{h_i}$，令 $h_n$ 最先、$h_1$ 最后趋零。由 (3)，
$$
 \limsup \mathcal A(P^{(n)},\delta_0;P^{(n)},H)
             \le \frac{n-1}{2n}[b(H)+T(H)]+\frac{C_H}{n}.             \tag{5}
$$
确实对 $i<j$，$\mathcal A(P_{h_i},\delta_0;P_{h_j},H)$ 先给 $V(P_{h_i},H)$，再给 $T(H)$，交换两宽度则得 $b(H)$。对 $i=j$，用[两条合并边的估计](opposite.md#合并距离)及其[无平方和版本](sign.md#结论)，把固定零点在一座单位盒上共同平移，另两枚位置离它均至多 $C h_i$，按两枚归一化概率窗的密度及 $d_{h_i}\asymp a_{h_i}$ 即得 $C_H$。

取任意实 $u$。由两对半正定性，
$$
     \mathcal A(F-uP^{(n)},\delta_0;F-uP^{(n)},H)\ge0 .
$$
依次用 (3)、(5)，送 $n\to\infty$，再看二次式判别式得 (1)。若 $c=0$，[单腿 Cauchy](oneleg.md#两个近点继续合并)给 $T=0$，故 $b=0$，(1) 给 $B=V=0$。最后[小窗的一根腿](opposite.md#小窗的一根腿)的证明中有
$$
       \mathcal A(q_h,q_h;q_h,q_h)
          \lesssim a_h^2 \mathcal A(q_h,F;q_h,F)
$$
对一枚固定正大窗 $F$。右边为 $o(a_h^3)$，即证 (2)。
