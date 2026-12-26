# 全分量整盒报告的似然正矩

**研究推导，待复核。** 合用[全轴报告的反射薄层](../replica/noise.md#薄层的对数似然)与[精度凸性](../curvature/renyi.md#有限维精度凸性)。在可积二荷纪录上，对任意给定的最大精度，整盒似然相对纯噪声有严格高于一次的统一正矩。还可允许精度增长，或保留临界平方求和的损失。正矩本身不需要 W。

## 尺度和结论

三维最近邻零场单位球面模型，固定有限整数 $N\ge3$。先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的热力学极限态。令 $G(i,j)=2\mathbb E s_i^1 s_j^1$，$g_R=G(0,Re_1)$。取 $R$ 倍固定有界长方体的格点盒，令 $U$ 为盒内全部 $\sqrt2\,s_i/\sqrt{R^3g_R}$ 的坐标拼成的列。设有 $1<\rho<2$，在盒及其所用的固定倍扩张内
$$
          G(i,j)/g_R\le C\left(\frac{R}{1+|i-j|}\right)^\rho .
                                                                     \tag{1}
$$
可积二荷纪录给 $1<\rho<3/2$ 的此式，见[普通点的高阶预测和差分](../discovery/tilt/leg.md#普通点的高阶预测和差分)及[全轴报告](../replica/noise.md)。宽纪录给 $3/2<\rho<2$ 的版本，见[普通增长](../twoplane/regular.md#结论)。记
$$
       J_R=
       \begin{cases}
          1,&\rho<3/2,\\
          1+\log R,&\rho=3/2,\\
          R^{2\rho-3},&\rho>3/2 .
       \end{cases}
$$
给一份高斯报告，允许[有限步自适应线性测量](../posterior/prediction.md#有限总精度)，总精度矩阵至多为 $T I$，$T\ge1$。设 $\gamma$ 为同一方案下把信号置零所得的报告律，$L$ 为真实报告相对 $\gamma$ 的密度。于是有
$$
 \boxed{\qquad
     \log\int L^{1+\delta}\,d\gamma
              \le C\delta\big(T^{1+\rho}+T^2 J_R\big),
                \qquad 0\le\delta\le c/T .
           \qquad}                                                 \tag{2}
$$
常数只依赖固定几何、模型和 (1) 的参数。特别在 $\rho<3/2$ 时，任意固定 $T$ 都有 $L^{1+\delta}(\gamma)$ 界。这里未对给定 $T$ 优化可用的 $\delta$。

若在 $R$ 的此列上另有 W 且 $\rho<3/2$，记 $L_{\rm G}$ 为把 $U$ 换成同协方差中心高斯列，在同一方案中得到的纯噪声密度。则对每个固定 $T$ 有
$$
        \boxed{\qquad \|L-L_{\rm G}\|_{L^{1+c'/T}(\gamma)}
                          \longrightarrow0 .\qquad}                 \tag{3}
$$
常数 $c'>0$ 也可取成不依赖 $T$。所有收敛对总精度在上述界内的方案一致。

## 反射时分开计费

先做完整的 $\sqrt T\,U+Z$，$Z$ 为独立标准高斯。给定小常数 $a>0$，先假设 $1\le T\le aR/2$，取
$$
                  m=\lfloor aR/T\rfloor,\qquad l=m/R\asymp a/T .
$$
在第一轴每 $m$ 层一组，按奇偶分成两份。每份只在所保留的组中按 $2T$ 读全部坐标。按[似然幂积分的精度凸性](../curvature/renyi.md#有限维精度凸性)，完整精度 $T$ 的幂积分至多为两份的平均。该凸性只用有限维有界输入，与分量数无关。

固定一份，沿第一轴依次读。每组 $D$ 与以前的报告之间有一整组间隔。取间隔内的一张真反射面，使 $D$ 到面距离至少 $m/2$；第一组可向盒外选。给出面及此前半空间的真自旋，记 $q_D$ 为 $D$ 上精度 $2T$ 的条件报告密度，参考仍为纯噪声。两次独立抽取 $D$ 内的自旋，作一次高斯积分，再用[整层条件独立](../../ising-ii/plane.md)把另一份换成镜像，得到
$$
           \mathbb E\int q_D^2\,d\gamma_D
               =\mathbb E\exp\left(2T\sum_{i\in D}
                                     U_i\cdot U_{\theta i}\right).
                                                                     \tag{4}
$$
镜像超出原盒时仍用同一磁单位。

给 (4) 的指数级数取第 $r$ 项。每个位置有一根本侧腿和一根镜像腿，同一位置编号的两根腿用同一色。合并全部实色只增大各矩，由实配对非负。再把单轴展开为两个平面荷，按[有重数的积和式](../discovery/charge.md#带重数的两端)上界，得到 $C_N^r$ 乘全部配对的二点乘积和。颜色选择、同一实配对可能对应的荷取法都只付常数的 $r$ 次幂。

把每个编号的两根腿缩为一个位置变量，按二点配对边形成无向圈。长一的圈只能是点和本点的镜像，单圈代价至多
$$
                     b=C l^{1-\rho},
$$
因为距离至少 $m$，而 $D$ 的格体积至多 $C l R^3$。长度至少二的圈都可用同一个对称非负矩阵
$$
               H(i,j)=C R^{-3}
                     \left(\frac R{1+|i-j|}\right)^\rho,\qquad i,j\in D
$$
支付，跨面时只增大距离。由 (1) 和二维切向壳求和，逐层的行和至多 $C/R$，故
$$
              \|H\|_{\rm op}\le C l,\qquad
              \operatorname{tr}H^2\le C l J_R .
$$
后式固定一点，另一点在整个三维盒中对平方核求和，再对第一点用 $D$ 的体积。于是长 $j\ge2$ 的圈只需付
$$
               \operatorname{tr}H^j
                       \le (Cl)^{j-2}\operatorname{tr}H^2 .
$$
这里保留了 $j-2$ 个行和，尤其在 $J_R$ 增长时也只付一次平方求和。

给定 $r$ 枚编号，把各圈定向得到一个排列，每个编号指定两腿中的一根为出腿即可复原配对，故每个排列至多付 $2^r$ 种选择。若长 $j$ 圈各有 $n_j$ 个，排列计数为 $r!/\prod_j(j^{n_j}n_j!)$。消去指数级数的 $r!$ 后求和，有
$$
 \begin{aligned}
      \log \mathbb E\int q_D^2\,d\gamma_D
       &\le C_N T b+
             \sum_{j\ge2}\frac{(C_N T)^j}{j}
                         (Cl)^{j-2}\operatorname{tr}H^2\\
       &\le C\left(T l^{1-\rho}+T^2 l J_R\right).
 \end{aligned}                                                       \tag{5}
$$
这里预先取 $a$ 使 $C_N T C l\le1/2$。长一的圈在指数内单独求和，即使它的总量大也不限制收敛半径。

## 由各组条件密度合成

若 $q_D$ 只给出此前各组的报告，(5) 仍由条件 Jensen 成立，因为此前报告可从被给出的半空间和独立噪声产生。在真实报告律下，$\mathbb E q_D$ 恰等于平均条件二次积分。总密度为这些条件密度的乘积，组数 $n_*\le C/l$。对 $0\le\delta\le1/n_*$ 作 Hölder 再用 Jensen，
$$
       \mathbb E_{\rm true}\prod_D q_D^\delta
                 \le \prod_D(\mathbb E_{\rm true}q_D)^\delta
                 \le \exp\{C\delta(T l^{-\rho}+T^2 J_R)\}.
$$
奇偶两份共同适用，故得 (2) 的完整报告版。若 $T>aR/2$，直接对原信号混合用 Jensen，
$$
        \int L^{1+\delta}\,d\gamma
          \le\mathbb E\exp\{\delta(1+\delta)T|U|^2/2\}.
$$
由于 $|U|^2\le C/g_R\le C R^\rho$，末步由 (1) 在对角给出，仍得 (2)。

完整报告可按同一个概率核产生总精度不超过 $T I$ 的自适应方案。也可在实际方案以后补足一份高斯，使总精度为 $T I$，补足后的充分统计量与原向量同维，给定信号时为均值 $T U$、协方差 $T I$ 的高斯。给定这一统计量后，历史的条件律不依赖信号，因为似然只通过统计量出现。见[有限总精度](../posterior/prediction.md#有限总精度)，也可按[补读的指数鞅](one.md#对所余精度作投影)计算。因此用条件期望收缩即有 (2) 的一般形式。

## 固定精度和匹配高斯

令 $A=\mathbb E U U^\top$。在 $\rho<3/2$ 时由 (1) 有 $\|A\|_{\rm HS}\le C$。设 $\lambda_j$ 为 $A$ 的特征值。完整高斯报告的正矩满足
$$
       \log\int L_{\rm G}^{1+\delta}\,d\gamma
          =\frac12\sum_j
             [-\delta\log(1+T\lambda_j)-\log(1-\delta T\lambda_j)]
             \le C\delta T^2
$$
只需取 $c$ 使 $\delta T\max_j\lambda_j\le1/2$。因此真实与匹配高斯在同一纯噪声空间中都有 (2) 所示的正矩。W 下[完整报告的总变差](../replica/noise.md#从定阶张量到总变差)给一次范数收敛，插值即得 (3)；自适应方案仍按同一个概率核投影。

同时，固定 $T$ 时任意固定 $q>0$ 都有 $\int L^{-q}\,d\gamma\le C_{q,T}$，不要求 W。确实以最大精度 $T'=2(1+q)T$ 的完整报告开始，(2) 和一次积分为一给出平方根积分的统一正下界。按[反向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)降到 $T$，再用条件 Jensen 即得。这里参考为纯噪声。将分母换为匹配高斯时，单独的高斯密度未必具有任意阶正矩。
