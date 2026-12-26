# 一枚固定离散散度能否定住两份慢变因子

**条件推导，待复核。** 用[六对固定模板及其相对定标](../stress/ratio.md)的全格距共形磁场、$B>0$、标准柱曲率界及匹配单环。固定该文的两套模板，按全部立方像和极化放到一张对称无迹矩阵 $U$ 中。即在对角子空间线性取 $U_{ii}=U_D(e_ie_i^t-I/3)$，在非对角子空间取 $U_{ij}=U_F((e_i e_j^t+e_j e_i^t)/2)$。这样
$$
       n^3 U_{ij}/w_A(n)\longrightarrow -T_{ij},
       \qquad A=D\ (i=j),\quad A=F\ (i\ne j)
$$
在分离核及各次位置差商中成立，$w_D,w_F$ 为正慢变。以下 $\nabla_i f(x)=(f(x+e_i)-f(x-e_i))/2$ 用格步单位。任选固定 $c>0$，记
$$
       Y_j=\nabla_j U_{jj}+c\!\sum_{i\ne j}\nabla_i U_{ij}.
$$
这里对第一项的 $j$ 不求和。$V_{ii}=U_{ii}$，$V_{ij}=c U_{ij}$（$i\ne j$），于是 $Y=\nabla\cdot V$。

## 结论

只要存在 $c>0,\delta>0$ 使
$$
                \boxed{\qquad m_r(Y)=O(r^{-4-\delta}),\qquad}        \tag{1}
$$
就有两份 $w_D,w_F$ 各自趋于正常数，且 $w_D/w_F\to c$。这里 $m_r$ 是[自由盒预测](fourth.md)的逐分量最大值。(1) 尚未证明。只用一张坐标镜面的 $O(r^{-4-\delta})$ 反射范数也可，由[六条方臂 (11)](../screen/crossbox.md#任意幂的传递)立即转成 (1)。

实际只要对 $Y$ 测两个由远处一枚磁点定义的标量。令 $\lambda$ 为[任一局部内部向量的单磁系数](magnetic.md)，置
$$
                       g_j(x)=\lambda(Y_j(x)s_0).
$$
固定光滑径向 $\chi$，在单位球内为一，在半径二以外为零。另取非零非负光滑 $h$ 紧支于 $(1,2)$，令
$$
 H(z)=h(|z|)\Big(\sum_i\widehat z_i^4-\frac35\Big),\quad
 D_r=\sum_{x,j}\big(\chi(x/(2r))-\chi(x/r)\big)x_j g_j(x),\qquad
 A_r=\sum_{x,j} H(x/r)x_j g_j(x).
$$
其中 $\widehat z=z/|z|$，零邻域用零延拓。则 (1) 可以换成如下两项，只需二幂 $r=2^k$：
$$
          \boxed{\qquad
                  |D_r|+|A_r|=O(r^{-\delta}).
          \qquad}                                                   \tag{2}
$$
两项虽是有号读数，仍只涉及同一枚固定离散散度。若只问收敛到**有限值**，允许零，第一项还可减弱成 $\sum_k D_{2^k}$ 收敛，第二项只需 $A_r\to0$。这里没有由极限定标存在反推幂次速率。

## 单磁系数如何读出通量

对任意光滑紧支 $\psi$ 在原点附近为常数，定义
$$
       Q_r(\psi)=\sum_{x,i,j} \nabla_i(\psi(x/r)x_j)\,V_{ij}(x)
                       =-\sum_{x,j}\psi(x/r)x_jY_j(x).
$$
第一式的非零和在固定厚壳内，因为迹逐点为零。第二式是格点求和分部的精确等式。把第一式分别限于 $i=j$ 和 $i\ne j$，记两份之和为 $Q_{D,r}(\psi)+c Q_{F,r}(\psi)$，$c$ 始终提到外面。则
$$
 \boxed{\quad
    \frac{\lambda(Q_{A,r}(\psi)s_0)}{w_A(r)}
       \longrightarrow
       C_A(\psi)=\frac{3\Delta}{8\pi}
       \int\sum_{(i,j)\in A}
           \partial_i(\psi(z)z_j)\,
              \frac{\widehat z_i\widehat z_j-\delta_{ij}/3}{|z|^3}
                      \,d^3z .
 \quad}                                                             \tag{3}
$$

证明时取 $b$ 充分大使所有厚壳支撑在 $Q_{br/2}$，$z(r)=\langle s_0^1 s_{re_1}^1\rangle^{1/2}$。由[相对定标的预测界](../stress/ratio.md#倍增)，固定小 $\alpha>0$ 时 $m_{\lfloor\alpha r\rfloor}(U_{ij})\le C_\alpha r^{-3}w_A(r)$。在每个求和位置与原点分别取半径 $\alpha r$ 的内核预测，再切出两处四倍盒。对连同 $Q_{br}$ 边界在内的联合律用固定比例删边上盖，或对边界测试取上确界。单磁腿预测至多 $C_\alpha z(r)$，每个格差系数一致有界，故
$$
           m_{br}(Q_{A,r}(\psi)s_0)\le C_\psi w_A(r)z(r).
$$
由[单磁系数 (1)](magnetic.md#一枚远磁点对任意局部向量的幂次定标)，在 (3) 把 $\lambda$ 换成距原点 $Mr$ 的磁腿比，归一误差至多 $C_\psi M^{-\eta}$，先取固定大整数 $M$。令 $r\to\infty$，按分离核收敛取 Riemann 和。随后送 $M\to\infty$，由[标准应力的三点定标](../stress/diagonal.md#非零性与-ward)，
$$
       \lim_{M\to\infty}
       \frac{\langle T_{ij}(z)\Phi^1(0)\Phi^1(Me_1)\rangle}
            {\langle\Phi^1(0)\Phi^1(Me_1)\rangle}
             =-\frac{3\Delta}{8\pi}
                 \frac{\widehat z_i\widehat z_j-\delta_{ij}/3}{|z|^3}.
$$
在所用紧壳上一致。模板另有一个负号，得 (3)。两个极限的次序由幂次单磁定标控制，没有直接把发散的相对距离代入分离核收敛。

## 径向和立方四次各测一项

在径向 $\chi$ 上，角平均用 $E\sum_i\widehat z_i^4=3/5$，得
$$
               C_D(\chi)=-2\Delta/5,\qquad
               C_F(\chi)=-3\Delta/5 .
$$
在 $H$ 上，和为零，因为上式三点核离原点无散度。分别求对角散度，写 $K_{ij}=(\widehat z_i\widehat z_j-\delta_{ij}/3)|z|^{-3}$，则
$$
      \sum_j z_j\partial_j K_{jj}(z)
           =-5|z|^{-3}\Big(\sum_i\widehat z_i^4-\frac35\Big).
$$
分部积分给 $C_D(H)=-C_F(H)>0$。因此记 $B_r=\lambda(Q_r(\chi)s_0)$，有
$$
 \begin{aligned}
     B_{2r}-B_r&=-D_r,\\
     B_r&=-\frac{\Delta}{5}(2w_D(r)+3c w_F(r))
                                    +o(w_D(r)+w_F(r)),\\
      -A_r&=C_D(H)(w_D(r)-c w_F(r))+o(w_D(r)+w_F(r)).
 \end{aligned}                                                       \tag{4}
$$
若第一行在二幂上可和，第二行使两份慢变因子有界；若再有 $A_r\to0$，后两行使它们都收敛。由固定比例的慢变性，从二幂回到所有整数。若 $D_r$ 有 (2) 的幂降，但 $B_\infty=0$，则 $|B_r|=O(r^{-\delta})$，与正慢变的第二行矛盾。故两份极限都严格正。

最后若有 (1)，对 (2) 的每枚 $Y_j(x)s_0$ 仍在两处换成自由盒预测，如同 (3) 的证明得 $m_{br}(Y_j(x)s_0)\le C r^{-4-\delta} z(r)$。由单磁定标的第一行 $|g_j(x)|\le C r^{-4-\delta}$，只需 $r\le|x|\le4r$。按 $O(r^3)$ 项及 $O(r)$ 权重求和即得 (2)。
