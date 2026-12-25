# 给定全部微盒外部的条件局部极限

**格点推导，待复核。** 对[包围内盒的真角积分](shell.md)给出更强结论。可以同时给出真内端与真外端，报告只取有限个积分时甚至不用分箱。证明对全格距成立，不假设体场已经收敛、二点平方可积、外部的有限秩结构或正边界磁化速率。

## 条件报告的总变差

三维最近邻零场 XY，$\beta=\beta_\chi$，取全格自由态。沿用[取样位置与格宽](noise.md)，$0<\lambda_R=l^3/(b^2R^3)\to 2/t<\infty$，固定多路，任意两点距离至少 $cl$。设体磁场为 $V_R(x)=s_{\lfloor Rx\rfloor}/b$，$b=b(1/R)$。每条路观测
$$
       Z_R^a(f)=\sqrt{2v}\sum_{i\in I_a}f(x_i/R)s_{x_i},
          \qquad v=l^3/R^3,
       \qquad Y_R^a=\sqrt t\,V_R|_D+W^a ,
$$
$W^a$ 为彼此独立且独立于自旋的标准双分量白噪声。$D$ 是固定有界长方体或有限长方体的并。对每个取样点挖去原格半径 $r=r_R$ 的立方体，$r\to\infty$、$r/l\to0$。$\mathcal E_R$ 为全部余下自旋生成的事件域。

固定 $m$ 个实向量测试 $f_j$，可以各自混合多条路，取在 $D$ 上限制的光滑函数。将每条路按两个实轴展开，设 $f_j$ 的 Gram 矩阵 $\Sigma$ 在 $L^2(D;\mathbb R^{2k})$ 中正定。令 $Z_R,Y_R$ 表相应的 $m$ 维读数。则

$$
       \boxed{\qquad
       \mathbb E\|\mathcal L(Z_R\mid\mathcal E_R)
                -\mathcal L(Y_R\mid\mathcal E_R)\|_{\rm TV}
                  \longrightarrow0 .
       \qquad}                                                      \tag{1}
$$

允许更小的条件事件域。因此只要原格点报告位于某个开壳中，位置到两端的距离均为固定正比例，就可同时保留两端的**全部真自旋**，不论它们的几何形状。两端与 $Z_R$ 或 $Y_R$ 的联合概率律总变差趋零。对任意固定两端记录 $A,B$，记
$$
   \Lambda_Z(A,B)=\int \mathcal L(A\mid Z=z)\otimes
                   \mathcal L(B\mid Z=z)\,d\mathcal L(Z)(z).
$$
由 (1) 可得
$$
 \|\Lambda_{Z_R}(A,B)-\Lambda_{Y_R}(A,B)\|_{\rm TV}\to0.             \tag{2}
$$
事实上将联合律共同搬到同一报告边缘时，边缘差至多为原差，两个单侧条件核的平均差各至多为两倍原差，再对乘积使用三角不等式。给定报告后的平均条件总变差也可同样代换。这里始终只取固定有限个报告积分，$S_R$ 的整张角度表另见[壳上的有限逼近](shell.md)。

## 微盒内部恰好产生全部新增方差

记 $M_R=\mathbb E[Z_R\mid\mathcal E_R]$。给定 $\mathcal E_R$，各盒中心自旋独立。由[自由态的固定块混合 (2)](../../ising-ii/mixing.md)，每个中心自旋的条件律到均匀圆周律的总变差，取真实期望后为 $o(1)$，对所有中心一致。因为 $\mathcal E_R$ 包含在每个单独微盒的外部事件域中，条件压缩即得。对协方差矩阵逐项求和，使用 $v\# I_a=O(1)$，有
$$
          \operatorname{Cov}(Z_R\mid\mathcal E_R)
                   \longrightarrow \Sigma\qquad\text{于 }L^1 .     \tag{3}
$$

令 $B_R$ 为目标报告的无噪均值向量，即 $\sqrt t\,V_R$ 的相应读数。将 $B_R$ 中所有挖掉的格胞置零为 $B_R^\circ$。因为普通二点的行和在有界窗内至多为 $C X_R$，有
$$
       \mathbb E|B_R-B_R^\circ|^2\lesssim
               \#\{\text{被挖去的自旋}\}/R^3=O((r/l)^3).
$$
另一方面[稀疏二点的两端消去](noise.md)直接给
$\mathbb E|Z_R-B_R|^2\to\operatorname{tr}\Sigma$。这里用的是 $\lambda_R\to2/t$ 以及测试的格胞舍入误差。对边界格可以先按整格求和，沿固定分界薄层的误差由该文二点测度的局部边缘绝对连续性控制。两边计算
$$
       \mathbb E |Z_R-B_R^\circ|^2
             =\mathbb E\operatorname{tr}\operatorname{Cov}(Z_R\mid\mathcal E_R)
                       +\mathbb E|M_R-B_R^\circ|^2
$$
得到
$$
                \mathbb E|M_R-B_R|^2\longrightarrow0 .             \tag{4}
$$
所以只需证明给定微盒外部时 $Z_R-M_R$ 的条件局部极限。由非退化高斯的平移连续性，(4) 允许将条件高斯的均值换成 $B_R$ 后再作条件平均。

## Fourier 可积的统一尾

给定微盒外部的每个角密度，都是给定其余全体自旋时单点 Gibbs 密度的混合。后者有统一正下界及任意固定阶角导数的统一上界。故任一中心 $s_i$ 的条件特征函数满足
$$
        |\varphi_i(w)|\le
          \min\{\exp(-c\min(|w|^2,1)), C(1+|w|)^{-1/2}\}.
                                                                    \tag{5}
$$
第二项可将 $w$ 旋至第一轴。距相位 $\cos\theta$ 的两个驻点小于 $|w|^{-1/2}$ 处按长度估计，其余用一次分部积分，端点及 $|\cos\theta|/\sin^2\theta$ 的积分均只需所写幂次。第一项从密度拆出一份固定比例的均匀律。该律特征函数在零点有严格负二次项，离零时模严格小于一，无穷处用第二项。中心化不影响 (5)。

令 $n=v^{-1}$。在 $Z_R$ 中第 $i$ 枚自旋的系数矩阵记为 $C_i\in\mathbb R^{m\times2}$。由测试的有界性及 Gram 非退化，
$$
         \|C_i\|\le C n^{-1/2},\qquad
         \tfrac12\sum_i C_i C_i^{\mathsf T}\to\Sigma,\qquad
         \#I\le C n .
$$
所以对每个 $u\in\mathbb R^m$，至少有 $c n$ 项满足 $|C_i^{\mathsf T}u|\ge c |u|/\sqrt n$。由条件独立及 (5)，条件特征函数在 $|u|\le\sqrt n$ 被 $e^{-c|u|^2}$ 控制，在 $\sqrt n<|u|\le M\sqrt n$ 被 $e^{-cn}$ 控制。在更外部可用
$$
                   (C\sqrt n/|u|)^{cn/2}.
$$
固定 $M>2C$，后两段的积分都趋零。因此 Fourier 尾一致可忽略。

对每个固定 $u$，将条件乘积按二次展开，三阶余项和为 $O_u(n^{-1/2})$。由 (3)，条件特征函数在一阶均值下趋于 $e^{-u^{\mathsf T}\Sigma u/2}$。由刚得的尾界和 Fourier 反演，条件密度与相应高斯密度的上确界差的一阶均值趋零。对任意固定有界球积分后，在球外使用统一二阶矩界，就得到条件总变差收敛，证明 (1)。
