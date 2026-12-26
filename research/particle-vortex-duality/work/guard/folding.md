# 物理格距下的反射调制

**研究推导，待复核。** 继续用[有限环面的反射调制](fold.md)。现在宽度随去格距一起变动，关心的是固定物理尺度的随机表。记全环面物理体积为 $V$，最细格步为 $\epsilon=d5^{-N}$，$Y=*\mathfrak f$。用
$$
       \mathcal M_{N,n}(r,A)
           = V^{-1}\log\mathbb E_{N,n}
                 \exp\{ r c_e\epsilon^{3/2}\sum_{x,j} A_j(x)Y_j(x)\},
       \qquad c_e=e/(2\pi).
$$
$x$ 这里可取第 $j$ 方向对偶边的中心。

## 结论

固定物理宽度 $K>0$ 和速率 $\lambda>0$。可在边长 $2n$ 格步的正方环面上取实表 $A$，各坐标模至多一，表的律平移不变，与真空独立。每个固定 $N$ 先沿充分大共同整除周期送 $n\to\infty$，则对实际恒磁源有
$$
      G_N(t,r e_1)
          \le \liminf_{n\to\infty}\mathbb E_A\mathcal M_{N,2n}(r,A)
                    \qquad (|r|\le1,\ \epsilon\le1).
                                                                    \tag{1}
$$
常数无需跨层一致。先送 $n$ 再送 $N$，对每个分量，格位移趋近任意给定的物理位移 $x$ 时，不减均值的二点函数趋于 $C_j(x)$，在物理位移紧集上一致。具有三项性质，

* $C_3=0$，$C_1(0)=C_2(0)=1/2$。
* 在固定的 $d\mathbb Z^3$ 上采样，每个 $j=1,2$ 的谱可写成两份正测度之和。第一份对三维归一 Haar 的密度至多为 $C_{K,\lambda,d}<\infty$，第二份的总质量至多为 $C(\lambda K)^2$。
* 对每个固定 $x$，先送 $\lambda\downarrow0$，再送 $K\to\infty$，$C_j(x)\to1/2$，$j=1,2$。同样在物理紧集上一致。

## 固定参数下的极限

在[面对角和三轴反射](fold.md#两个面对角)取 $k$ 为最接近 $K/\epsilon$ 的正偶整数，$\alpha=\lambda\epsilon$。起始格步实源是 $\epsilon r$，故该页 (1) 除以 $\epsilon^3$ 取热力学极限得 (1)。最后另加一次均匀随机的整格平移。周期可要求最终被每个指定固定整数整除。

写方波的非零频率为 $\theta=\pi m/k$，$m$ 遍历 $-k<m<k$ 的奇数，权为
$$
      \omega_{m,k}=\frac1{k^2\sin^2(\pi m/(2k))}
                    \le C/m^2,\qquad
          \omega_m=\lim_{N\to\infty}\omega_{m,k}=\frac4{\pi^2 m^2}.
$$
由两段各 $k$ 项的几何和，或直接由[初始自相关 (4)](fold.md#随机反射)计算。权和为一。固定一枚 $m$，$q=\pi m/K$。在相应方向用 $\cos(\theta r)$ 作初值，$r$ 为格步位移。第三向用 $q=0,\theta=0$。按该页 (5) 的两种演化，物理位移 $x$ 上的极限分别为
$$
 \begin{aligned}
   c_+(x;q)&=1-q\int_0^{|x|} e^{-\lambda y}\sin(qy)\,dy,\\
   c_-(x;q)&=e^{-\lambda |x|}
                      \big(\cos(qx)-\lambda\sin(q|x|)/q\big) .
 \end{aligned}                                                       \tag{2}
$$
第二式在 $q=0$ 取连续值。具体地，以 $\lambda$ 为时间，格上的生成元是 $\epsilon L_\pm$。在 $0\le\epsilon r\le R$ 各行绝对和至多 $2R+2$，保持该有限段。对光滑或 Lipschitz 偶函数采样后，两行格和是以下极限生成元的 Riemann 和，
$$
           \mathcal L_\pm c(x)=-|x|c(x)\pm\int_0^{|x|}c(y)\,dy .
$$
角标的正负只区别积分项的符号。跨切口的位移从负到正按 $2\epsilon$ 间隔遍历，按偶性合并后即得系数一。式 (2) 直接微分满足此方程，在每个有限时间段对 $x$ 有共同 Lipschitz 界。用有界矩阵的变常数公式，离散解与采样解之差至多为 $e^{(2R+2)\lambda}$ 乘初始误差与累积 Riemann 和误差之和，故紧集一致。

因此 $j=1,2$ 各有
$$
  C_j(x)=\tfrac12\sum_{m\ {\rm odd}}\omega_m\,
        c_+(x_j;q)c_-(x_{3-j};q)c_-(x_3;0) .                       \tag{3}
$$
各一维因子是平稳协方差的极限，绝对值至多一。故可先只取有限个 $m$，再用权尾，得全部一致性断言。特别分别送 $\lambda\downarrow0,\ K\to\infty$ 时，对所有固定 $m$ 都得到常量一。

## 固定物理网格上的谱

第一个因子为
$$
   c_+(x;q)=\frac{\lambda^2}{\lambda^2+q^2}
        +e^{-\lambda|x|}
              \frac{q^2\cos(qx)+\lambda q\sin(q|x|)}
                   {\lambda^2+q^2}.
$$
在 $d\mathbb Z$ 上，减去常数后的序列绝对和至多 $C_{\lambda,d}$，因此对应有界连续谱密度。常数项是零频原子，剩下的密度非负。$c_-$ 的对应绝对和也至多 $C_{\lambda,d}$，因 $\left|\sin(qx)/q\right|\le |x|$。三维乘积中只将 $+$ 的原子部分分出，其质量至多 $\lambda^2/(\lambda^2+q^2)\le(\lambda K/\pi)^2$。有界部分的密度对 $m$ 一致有界，再按 (3) 加权即可。
