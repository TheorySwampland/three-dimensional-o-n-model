# 两条光锥坐标给全部自旋的初级谱界

**条件定理，研究推导待复核。** 继续用[反足磁对的球柱估计](packet.md)的空间与归一化。四点共形，$1/2<\Delta<1$。对于 $E\ge2$，$0\le j\le E$，置 $L=1+E-j$。则
$$
     \boxed{\qquad
          \sum_{|d-E|\le1}\frac{b_{d,j}^2}{2j+1}
                    \ \lesssim
                    E^{2\Delta-2}L^{2\Delta-5/2}.
               \qquad}                                             \tag{1}
$$
常数不随 $j,E$ 变。特别是 $E-j$ 有界时，单位窗内 $b_{d,j}^2$ 之和为 $O(E^{2\Delta-1})$。由[初级酉界](../stress/radial.md#截能生成元)，$j\ge1$ 时 $d\ge j+1$，故不遗漏 $j>E$ 的谱点。

当 $j\le E/2$ 时已有[固定比例的结论 (1)](packet.md#结论)。以下取 $E/2\le j\le E$，只需 $E$ 充分大。保留[两片球柱与 Gram 核 (2)](packet.md#局部球柱与光锥边值)。特别地，两臂分别在 $e_1,-e_1$ 的小片，两份实时间都在零附近。内积中同一臂的两份磁点允许沿光锥作保持二次型的缩放。

## 反足点附近的两个局部图

第 $i=1,2$ 臂的球面位置分别写成
$$
         n_i=(-1)^{i-1}(\cos\ell_i\cos\theta_i,
                         \cos\ell_i\sin\theta_i,\sin\ell_i),
        \qquad a_i=(s_i+\theta_i)/2,\quad b_i=(s_i-\theta_i)/2 .
$$
这里 $s_i$ 为球柱实时间，$a_i,b_i$ 只是局部坐标。对每臂独立换元，略去下标，置
$$
 \begin{aligned}
      J&=\cos s+\cos\ell\cos\theta,\qquad
      U=\frac{\sin s+\cos\ell\sin\theta}{J},\\
      V&=\frac{\sin s-\cos\ell\sin\theta}{J},\qquad
      Y=\frac{\sin\ell}{J},\qquad
      A=\arctan U,\qquad B=\arctan V .
 \end{aligned}
$$
这是中心附近的光滑坐标，$J$ 近二。在赤道上 $U=\tan a,\ V=\tan b$，故
$$
       |A-a|+|B-b|\lesssim \ell^2,\qquad |\ell|\asymp |Y| .
$$
对同臂未加撇及加撇的两点，令 $\delta U=U-U'$，其余同理。直接展开给出
$$
       2\big(\cos(s-s')-n\cdot n'\big)
                       =J J'\big((\delta Y)^2-\delta U\,\delta V\big).
                                                                    \tag{2}
$$
两侧分量的实时间边值相位在每支开类时锥内恒定，因为 $s-s'$ 在该锥上不为零。以下只用局部变换 (2)，没有对物理应力作球柱变换。

## 初级不降阶的测试

为免 $V$ 与磁点对向量重名，以下把[该向量](packet.md#局部球柱与光锥边值)记为 $\mathcal V$。取
$$
       A_\pm=(A_1\pm A_2)/2,\qquad B_\pm=(B_1\pm B_2)/2 .
$$
对 $\mathcal V$ 乘以下权在两份 $dU\,dV\,dY$ 上积分，所得向量记 $Z$，
$$
 \begin{split}
        E^{3/2} L^{1/2}
         \,\chi\big(A_+,B_+,\sqrt E\,A_-,\sqrt L\,B_-,
                                   \sqrt E\,Y_1,\sqrt E\,Y_2\big)
                \exp\big(-i(E+j)A_+-i(E-j) B_+\big).
 \end{split}                                                        \tag{3}
$$
$\chi$ 是在原点恒一、支在充分小固定球内的非负光滑窗。设该小球半径为 $\gamma$。绝对权的积分与一同阶。最低允许 $L=1$，此时第二条光向的相对窗有固定宽度。

计算投影时置 $T=(s_1+s_2)/2,\ v=(s_1-s_2)/2$，并令
$$
  R^2=\cos^2 v-|n_1+n_2|^2/4,\qquad
  H=\tfrac12\big(\cos\ell_1\,e^{2i a_1}
                     +\cos\ell_2\,e^{2i a_2}\big).
$$
由[初级的最高权矩阵元 (4)](packet.md#选择磁对及其初级投影)，最高权分量是
$$
       \frac{b_{d,j} A_j}{\sqrt{2j+1}}\,
                 e^{i(d-j)T} R^{d-j-q} H^j,\qquad
                              A_j\asymp E^{1/4}.
$$
确实 $H$ 是两点复位置差在最高权零向上的收缩除以二，包含共同的 $e^{iT}$。在 (3) 的支撑上有
$$
  R=1+O(\gamma^2/L),\qquad
  H=e^{2i A_+}\big(1+O(\gamma^2/E)\big),\qquad
  T=A_++B_++O(\gamma^2/E).
$$
第一项因为 $v$ 及球面偏离反足量都是 $O(\gamma/\sqrt L)$。第二项先用 $\ell_i^2=O(\gamma^2/E)$ 去掉纬度及 $a_i-A_i$ 的误差，所余两项之和除二为 $e^{2i A_+}\cos(2 A_-)$。若 $|d-E|\le1$，则 $|d-j-q|\lesssim L$。取 $\gamma$ 充分小后，(3) 中的相位与矩阵元相乘，再去掉实常系数，实部有一致正下界。由不同初级正交，
$$
             \sqrt E\sum_{|d-E|\le1} \frac{b_{d,j}^2}{2j+1}
                                      \lesssim \|Z\|^2 .              \tag{4}
$$

## 保持单臂光锥的两个伸缩

固定两份加撇位置。每一臂在未加撇位置用差坐标
$$
           u=E\,\delta U,\qquad v_0=L\,\delta V,\qquad
           y=\sqrt{EL}\,\delta Y .
$$
则 (2) 变为 $JJ'(y^2-u v_0)/(EL)$，体积元为 $(EL)^{-3/2}du\,dv_0\,dy$。在支撑上，
$$
              |u|\lesssim E,\qquad |v_0|\lesssim L,\qquad
                             |y|\lesssim\sqrt L .
$$
设 $(u^2+v_0^2+y^2)^{1/2}\asymp M$。单臂的奇性 $|d_i|^{-\Delta}$ 在此壳的绝对积分至多
$$
                         C(EL)^{\Delta-3/2} M^{3-2\Delta},         \tag{5}
$$
因 $y^2-u v_0$ 的零集在单位球面上光滑，且 $\Delta<1$。

要在 $M$ 上求和，取充分大固定常数以下的壳直接用 (5)。其余按方向分割，先看 $|u|\gtrsim M$ 或 $|v_0|\gtrsim M$，分别用
$$
         X=u\partial_u+\tfrac12 y\partial_y,\qquad
         X'=v_0\partial_{v_0}+\tfrac12 y\partial_y .
$$
两者均使 $y^2-u v_0$ 齐次，故作用于带相位核时仍有[保留光锥的导数估计](packet.md#局部球柱与光锥边值)。更具体地，(2) 的 $JJ'$ 及其它长边关于原始图坐标光滑，以上向量场的各次作用保持统一界。幂的边值沿流至多付频率的固定幂，可由小交比正规收敛吸收。这里的分部积分能沿流线进行，$X$ 的流把 $(u,v_0,y)$ 换为 $(e^t u,v_0,e^{t/2}y)$，$X'$ 则交换前两个变量。符号、类时支及局部可积性均保持。

记去掉负号的 (3) 相位为 $\varphi$。两种导数分别给
$$
         X\varphi=\frac{(E+j)u}{2E(1+U^2)},\qquad
         X'\varphi=\frac{(E-j)v_0}{2L(1+V^2)} .
$$
第一片的第一式绝对值至少 $c M$，第二片的第二式亦然。后一处用 $M$ 已充分大，$|v_0|\gtrsim M$ 迫使 $L$ 大，因而 $(E-j)/L=1-1/L$ 有正下界。两式的倒数再受相同导数任意固定次数仍为 $O(M^{-1})$。作用于 $\chi$ 时，每次 $X$ 至多付 $C(1+M/\sqrt E+|y|/\sqrt L)\lesssim\sqrt M$。这是因为此片 $M\lesssim E$ 且 $|y|\lesssim\sqrt L$。第二片每次 $X'$ 付 $C(1+M/\sqrt L+|y|/\sqrt L)\lesssim\sqrt M$，用 $M\lesssim L$。混合多次导数也有这些因子之积的界，按链式法则即可。

最后一片可取 $|u|,|v_0|$ 均小于 $M$ 的一个小常数倍，故 $|y|\asymp M$ 且 $|y^2-u v_0|\gtrsim M^2$。此时用 $M\partial_u$，相位导数的模仍至少 $c M$，核远离光锥，所需各阶导数仍有 (5) 的费用。窗每次至多付 $C(1+M/\sqrt E)\lesssim1$，因 $M\lesssim\sqrt L$。三片均用光滑的角度与壳分割，分割导数及散度只付常数。

所以各臂独立作 $l$ 次分部积分后，大壳上可把 (5) 的右侧乘 $C_l M^{-l/2}$。对两臂用不同的流或普通导数时，只须对[小交比展开 (2)](packet.md#局部球柱与光锥边值)分别作用，因子仍相乘。选择 $l>2(3-2\Delta)$ 后，两个壳参数都可求和。未加撇一侧的密度只付 $C E^{3/2}L^{1/2}$，加撇一侧按绝对值积分付常数，故
$$
             \|Z\|^2\lesssim
                       E^{3/2}L^{1/2}(E L)^{2\Delta-3}.
$$
结合 (4) 得 (1)。这里未估计相位偏离双扭率整数点的额外小量。
