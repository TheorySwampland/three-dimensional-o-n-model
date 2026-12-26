# 有序单极的 Goldstone 留数与磁通响应

**研究推导，待复核。** 沿用[长程序的横向正下界](stiffness.md)的角律及反射条件。本页把该处的混合反射 Cauchy–Schwarz 在每个格点动量上计算。得到一个无比较常数的下界，并从磁通法向谱中精确扣除同层项。

## 点量和不变角

记 $Z_x=e^{i\theta_x}$，$M$ 为其体积平均的 $L^2$ 极限，$m=E|M|^2>0$，$Y=c(D\theta-2\pi k)$。定义
$$
          W_x=\operatorname{Im}(Z_x\overline M),\qquad
              C_W(x)=E W_x W_0,\qquad K_i(x)=E W_0 Y_{x,i}.
$$
$Y_{x,i}$ 位于 $x+e_i/2$。写 $F_W(p)$ 为 $C_W$ 的 Fourier 密度，$\widehat K_i$ 按中点取相位，$\Sigma$ 为真实磁通 $X$ 的协方差乘子，$s_i=2\sin(p_i/2)$。取 $p=(p_i,q)$，$f_i(q)=\Sigma_{ii}(0,q)$，$U$ 为[式 (9)](stiffness.md#格点动量的序和闭性)前的低频本性上确界。则几乎处处
$$
 \boxed{\qquad
       |\widehat K_i(p)|^2
         \le F_W(p)\big(f_i(q)-\Sigma_{ii}(p)\big),\qquad
       m^2\le F_W(p)
          \left(\sum_i|s_i|\sqrt{f_i(p_{\ne i})-\Sigma_{ii}(p)}\right)^2 .
       \qquad}                                                      \tag{1}
$$
把单个坐标作为时间，$F_W(t,0)$ 在 $t\ne0$ 有连续代表。轴向留数
$$
     \mathcal G_W=\lim_{t\downarrow0}4\sin^2(t/2)F_W(t,0)
$$
存在、有限且与选轴无关。并有
$$
                       \boxed{\qquad U\,\mathcal G_W\ge m^2 .\qquad} \tag{2}
$$
$W$ 中已经含有一个不变角。若 $|M|^2=m$ 几乎处处，将 $W$ 换成相对于不变角方向的横向分量 $W/\sqrt m$，(2) 右边即为 $m$。不需要这个额外条件来读 (1)–(2)。

## 混合谱矩阵

[Poisson 角表示](maxwell.md#定理一有涡线代价的-villain-权)在正时间侧可放 $Z$ 和极向量 $Y$，在反射下 $Y$ 的法向分量反号。可直接用[切面的角积分](positive.md#格点反射正性)，或用实磁通源的一次微分。对每个反射平方，插入的 $M$ 以相应一侧的远盒平均逼近；反侧的平均也趋于同一个 $M$，所以联合反射正性保持。此处只需线性 $Y$ 穿过严格正的半步。真实通量与角表示各给不同的正测度。它们在二点上有
$$
      E(Y_eY_{e'})=c\mathbf1_{e=e'}-E(X_eX_{e'}).
$$
由于不变角的定义，$W_0$ 在平移不变子空间的正交投影为 $\operatorname{Im}(M\overline M)=0$。其反射谱没有零能原子。可用[角谱锥与预测](stiffness.md#角表示和谱锥的接入)，因为 $W_0$ 可按同层或正侧的有界角词逼近，(2) 的谱支撑条件在反射范数极限中保持。特别 $C_W(x)=O((1+|x|)^{-1})$，也可由该页 $|M|^2$ 加权律和角乘积的预测直接得到。

对时间零的 $W$ 和时间 $1/2$ 的 $Y_i$，联合转移给下列正矩阵谱测度：
$$
             \begin{pmatrix}d\sigma&d\kappa\\
                         d\bar\kappa&\lambda\,d\mu\end{pmatrix}
                           \succeq0 ,\qquad \lambda=e^{-E}.
$$
这里 $d\mu$ 为真实 $X_i$ 在经过其自身中点的时间面上的法向谱，含横动量变量。第二个对角项确为 $\lambda\,d\mu$，因为相隔 $n$ 步的反射乘积读 $-E Y_i(-1/2)Y_i(n+1/2)$，恰为 $E X_i(-1/2)X_i(n+1/2)$。任意横位移仍成立，由 $[0,1]$ 上各阶矩唯一性识别。第一项为 $W$ 的同层谱。混合项从 $K_i(n+1/2,\cdot)$ 起算，记号中仅在此处把边中点时间显式写出。

## 密度和轴值

为说明轴上取值的合法性，注意对任一固定 $n\ge0$，
$$
 |C_W(n,y)-C_W(n+1,y)|\le C_n(1+|y|)^{-3},\qquad y\in\mathbb Z^2 .
$$
沿 $y$ 的最大坐标作反射转移，时间变量成为该转移的横坐标。由[间隙微分 (3)](../../../ising-to-o-n/work/continuity/prediction.md#跨空带的微分)同样的乘子界及已得的 $1/|y|$ 衰减，时间二阶差分为 $O_n(|y|^{-3})$。再用时间反射偶性从零点作有限次求和即可。对含 $M$ 的向量，也可在对应镜面正侧用同层远平均作逼近，余下距离的范数平方正是相应两个 $W$ 的配对。

因此 $\lambda^n(1-\lambda)d\sigma$ 在横动量投影上有连续密度。由 $n=0$ 及无零能原子，$d\sigma$ 的横向边缘绝对连续。$d\mu$ 的横向边缘直接由 $c$ 控制，混合项亦绝对连续。按横向归一 Haar 测度分解，略去测度的横动量下标。记
$$
       D_\lambda(t)=(1-\lambda)^2+4\lambda\sin^2(t/2).
$$
则
$$
      F_W(t,q)=\int\frac{1-\lambda^2}{D_\lambda(t)}\,d\sigma_q .
$$
$t$ 离零时，商 $(1+\lambda)/D_\lambda(t)$ 可用关于 $\lambda$ 的多项式局部一致逼近。因此上述连续密度给出 $F_W$ 在 $t\ne0$ 上的连续代表，包括 $q=0$。乘上 $4\sin^2(t/2)$ 后的函数非负、对 $0<t\le\pi$ 递增，故下降到零频的极限存在且有限。闭式不把任意可测乘子直接限制到一条零测线。

## 精确扣除法向项

$K_i$ 在中点时间反射下为奇。对几乎所有 $q\ne0$，谱锥保证 $\lambda$ 与一分离，得
$$
       |\widehat K_i(t,q)|=
             \left|\int \frac{2\sin(t/2)(1+\lambda)}{D_\lambda(t)}
                                      \,d\kappa_q\right|.
$$
这是将半整数时间的正负两串几何级数相减得到的。用矩阵谱测度的 Cauchy–Schwarz，第一因子为 $F_W$，第二因子恰为
$$
 \int \frac{4\lambda\sin^2(t/2)(1+\lambda)}
                 {(1-\lambda)D_\lambda(t)}\,d\mu_q
                         = f_i(q)-\Sigma_{ii}(t,q).
$$
这给 (1) 第一式。另一方面以远盒平均逼近 $\overline M$，对有限支撑点表 $\xi$ 用[梯度源 Ward 式](stiffness.md#由六片通量读出-m)，有
$$
                   E W_0\langle D\xi,Y\rangle=m\xi(0).
$$
故 $|\sum_i s_i\widehat K_i(p)|=m$，得 (1) 第二式。

最后令 $q\to0$，$t\ne0$ 固定，用几乎处处等式的邻近点列和 $F_W$ 的连续性。$f_i(q)$ 的上极限至多 $U$，这是[横向单调性](stiffness.md#格点动量的序和闭性)及法向频率趋零的连续性。其余两项有 $f_j\le c$，因 $s_j\to0$ 消失。于是对每个 $0<t\le\pi$，
$$
                 U\,4\sin^2(t/2)F_W(t,0)\ge m^2 .
$$
这证明 (2)。该推导没有假定质量零时只有一个激发，也没有给出留数不等式的反向。仅知道 $U>0$ 时，(1) 不提供 $m>0$ 的结论。
