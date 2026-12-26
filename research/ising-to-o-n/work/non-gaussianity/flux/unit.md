# 单位向量测试的磁变分

**研究推导，待复核。** 用[投影余场](sector.md)及[幂尺度判据](phase.md)的有限盒。给定外界和割参数，写 $V(y)=Jy$，$p$ 为整色报告的概率，$A=L^2$。对实参数 $\epsilon>0$ 和有限维复向量函数 $u$，置
$$
      a_i(u)=\operatorname{Im}\langle u,\partial_i u\rangle,\qquad
      e(u)=\sum_i\|\partial_i u\|^2,
$$
内积对第二个变量线性。定义
$$
 \begin{aligned}
   M_\epsilon(p)
      &=\sup_{|u|=1}\int
             \left(\frac2\epsilon V\cdot a(u)-
                                \frac1{\epsilon^2}e(u)\right)dp\\
      &=\int |V|^2dp-\epsilon^{-2}
         \inf_{|u|=1}\int\sum_i
                     \|\partial_i u-\mathrm i\epsilon V_i u\|^2dp.
 \end{aligned}
$$
允许所有有限目标维数及 $W^{1,2}(p)$ 的测试，单位长度逐点几乎处处成立。由于正密度局部可比，弱导数可按通常的分布定义。标量相位 $u=e^{\mathrm i\epsilon F}$ 给
$$
                   T(p)\le M_\epsilon(p)\le\int|V|^2dp .
$$
此页把[有小旋度的测试](curl.md#条件)收紧为单位向量产生的电流，而且电流本身和产生它的能量同时出现。

## 结论

取任意固定 $b>0$，$\epsilon=L^{-b}$。若对某个固定 $\delta>0$，
$$
    \boxed{\qquad
         A^{-1}\int_{-1}^{0}\mathbb E_\sigma M_\epsilon(p)\,dt
                                             \lesssim L^{-\delta},
      \qquad}                                                       \tag{1}
$$
则体化学势增压 $g(\mu)$ 有严格超过二次的幂上界。未证明 (1)。

事实上考虑[逐次二分](sector.md#一次分裂)的任意有限前缀 $p=\sum_j\lambda_jq_j$。写 $w_j=\lambda_j\,dq_j/dp$。任取实光滑紧支 $F_j$，用
$$
          u_j=\sqrt{w_j}\,e^{\mathrm i\epsilon F_j}
$$
组成一根单位复向量。它的电流为 $\epsilon\sum_j w_j\nabla F_j$，能量为 $\epsilon^2\sum_j w_j|\nabla F_j|^2+\sum_j|\nabla\sqrt{w_j}|^2$。因此
$$
    M_\epsilon(p)\ge\sum_j \lambda_j T(q_j)
                      -\frac1{4\epsilon^2}\sum_j\lambda_j I(q_j\mid p).
$$
系数 $1/4$ 对应于以平方根梯度的平方乘四定义 Fisher 信息。在二分算法中选 $K=2\epsilon^{-2}$，该算法的逐步比较 $\Delta I\le 4\Delta T/(3K)$ 给
$$
        M_\epsilon(p)\ge\frac56\sum_j\lambda_j T(q_j).
$$
把有限前缀送到全部历史，投影能量按[递增子空间](sector.md#传到无限历史)收敛。因而 (1) 给出[无需组内谱隙的条件](phase.md)及结论。

为说明可测性，上确界也可只取一个可数族。对任意有限分量测试先改成
$(u,\alpha)/\sqrt{1+\alpha^2}$，$\alpha>0$。把前面的 $u$ 在 $W^{1,2}(p)$ 中用光滑紧支函数逼近，再对整根向量归一。因末分量严格正，固定 $\alpha$ 时归一化映射的导数一致有界，链式公式和逐点收敛子列给出同样的 Sobolev 逼近。光滑紧支函数可用可数表代替，再取正有理数 $\alpha$ 趋于零。

## 极值与稳定性

若允许目标为可分复 Hilbert 空间，则上确界不变且能达到。任一无限维测试先保留前 $m$ 个坐标，再以一个实坐标记录剩余部分的范数。能量不增，且被略去的电流与 $V$ 的配对趋于零，由平方可积性和 Cauchy 即得。

为取极值，把极大列都放在同一无限维空间。由 $|a(u)|\le\sqrt{e(u)}$，梯度平方积分一致有界。对输入空间 $L^2(p)$ 取实正交基，让每根向量关于前 $k$ 个基函数的 $k$ 枚向量系数经目标酉变换后都在前 $k$ 个目标坐标内，对所有 $k$ 同时办理。每根原向量的目标维数有限，故这可作到。由对角子列所有固定系数都可收敛。在 $L^2(p)$ 中截取足够多的**输入**基函数，剩余部分一致小。事实上可先限于大立方体，外部按单位长度付尾概率。其上以有限个小立方体的均值近似，由逐坐标 Poincaré 求和及密度在大立方体上的上下界可使总误差任意小。最后对有限张指示函数用相同输入基逼近。故有强 $L^2(p)$ 收敛，梯度弱收敛，极限仍为单位长度，磁能量下半连续。

对任一极值 $u$，有
$$
   \boxed{\qquad
        \int \sum_i\|\partial_i h-\mathrm i\epsilon V_i h\|^2 dp
             \ge\int |h|^2
                 \sum_i\|\partial_i u-\mathrm i\epsilon V_i u\|^2 dp
         \qquad}                                                   \tag{2}
$$
对所有光滑紧支标量复 $h$ 成立。确实加一个正交坐标，比较
$(\sqrt{1-t^2|h|^2}\,u,t h)$ 与 $u$，展开到 $t^2$。
交叉项没有贡献，因为 $\operatorname{Re}\langle u,\partial_i u-\mathrm i\epsilon V_i u\rangle=0$。

## 极值电流

记
$$
            b=\epsilon^{-1}a(u),\qquad
            P=\epsilon^{-2}e(u)-|b|^2\ge0 .
$$
则
$$
 \begin{aligned}
      \delta_p b&=\delta_p V,\qquad
      \|\nabla b-(\nabla b)^{\mathsf T}\|_{\rm HS}\le2\epsilon P,\\
      \int (P+|b|^2)\,dp&\le4\int |V|^2 dp,\\
      M_\epsilon(p)&=\int\big[2V\cdot b-|b|^2-P\big]dp .
 \end{aligned}                                                      \tag{3}
$$
首项按分布读。把 $u$ 乘 $e^{\mathrm i t F}$，对实光滑紧支 $F$ 取一阶变分即得。旋度按弱导数差读取，恰为 $\pm2\epsilon^{-1}$ 乘各 $\langle\partial_i u,\partial_j u\rangle$ 的虚部。每个 $\partial_i u$ 中平行于 $\mathrm i u$ 的实投影是 $\mathrm i\epsilon b_i u$；扣去它以后所有虚部不变，而总平方成为 $\epsilon^2 P$。普通 Cauchy 即给旋度界，分布公式可先在紧集上用光滑逼近。第二行由极值不劣于常数向量及 Cauchy 给出。

(2) 对实测试又给
$$
       \int h^2\big[P+|V-b|^2\big]\,dp
              \le \int h^2 |V|^2dp+
                                     \epsilon^{-2}\int|\nabla h|^2dp .
$$
因此可以把满足 (1) 所需的检验限于具备 (2)、(3) 的电流。旋度目前只有一次矩的直接上界，不能由此把它的平方代入[散度比较](green.md#一个实向量场的比较)。
