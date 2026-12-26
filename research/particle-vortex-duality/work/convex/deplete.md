# 在任意正质量中耗尽一块零增量区域

**研究推导，待复核。** 用[单极余因子的有限层读数](readout.md)。固定 $t\ge0$，$Q_L$ 是中心固定、物理边长 $L$ 的立方。取质量平方增量 $\nu_L=t\mathbf1_{Q_L^c}$。$q$ 是任一固定物理紧集内的中性荷表，荷列表固定，允许合并。每个 $N$ 先取共同容许周期极限，再送 $N$，最后送 $L$。先取[压强可微点](../gauge/limit.md#结论)并避开全部层例外，最后只用质量方向的单调性。

## 结论

有
$$
       \boxed{\quad
         \lim_{L\to\infty}\limsup_{N\to\infty}\limsup_{n\to\infty}
                \sup_q
          \left|\frac{H_{\nu_L}(q)}{H_0(q)}-1\right|=0 .
       \quad}                                                       \tag{1}
$$
极限式中两份配分在同一共同大周期上比较。用[有限层读数 (2)](readout.md#外部任意有界正质量)可等价地取 $\mathcal R_{\nu_L,N}-\mathcal R_{0,N}$。此处无需事先证明任一 $\mathcal R_{0,N}$ 有极限。

## 压强与盒平均

固定足够大的 $h$，取[有界探针 (5)](readout.md#取有限层代替标记)在局部质量 $0$ 的版本 $O=\Phi_{h,N,0,q}$，按高度 $m(h)$ 解释。它的上界 $B_h$ 可大但与 $N,n,q$ 无关。固定物理格盒边长 $D$ 为足够大的 $d$ 的整数倍，把含所有荷的 $Q_*$ 放在该盒内并留固定余量。按坐标镜像铺设各 $D$ 盒的读数 $O_a$，使各方向的镜面与细格的中键反射相合。若中心取整，可让这些盒与 $\epsilon$ 网格逐层相合，源读数和荷位一起移动。选择 $D$ 及共同体积使所有稀疏平移要求成立。

由[有隙探针的复制界 (4)](../gauge/return.md#有限高度的盒探针)，在齐次零增量的有限环面有
$$
          \frac1m\log\mathbb E_0 e^{z\sum_{a=1}^m O_a}
                   \le z\mathbb E_0 O+C_h z^2,\qquad |z|\le c_h .
                                                                    \tag{2}
$$
这里 $m$ 为全复制盒数。该证明对所选高度和固定物理支撑上的全部 $|O|\le B_h$ 一致，特别允许逐层选择 $q$ 和确定系数。若用标量噪声，先给定细数据按盒分别积分为有界读数。等价地在每种同向稀疏组内生成联合的增广律，原始数据支撑互离，所用噪声也分开。其余反射组按 Hölder 合并。并不要求粗化映射本身与反射可换。使用同一有限体积配平作零增量基线，冻结误差在每层极限时消失。

用 $k$ 个上述 $D$ 盒组成大立方 $Q$，$|Q|=k D^3$。在质量 $t$ 上用逐盒字母
$$
              \exp\{tT_N(\mathbf1_{D_a})/(2e)+z O_a\}
$$
作棋盘复制。$T_N$ 用共同加法中心。余盒用一，复制后的热源将全环面质量变回零，由 (2) 及[棋盘推导 (5)](../gauge/return.md#把局部指数放到棋盘)，有
$$
 \begin{aligned}
    &\frac1k\log\mathbb E_t
          \exp\{ t T_N(\mathbf1_Q)/(2e)+ z\sum_{D_a\subset Q} O_a\}\\
    &\qquad\le D^3 [P_{N,n}(0)-P_{N,n}(t)]
                       +z\mathbb E_0 O+C_h z^2 .
 \end{aligned}
$$
用 Jensen 估左边关于 $z$ 的增量，斜率为 $\nu=t\mathbf1_{Q^c}$ 下的平均期望。取两种符号得
$$
 \begin{aligned}
 \left|\frac1k\sum_{D_a\subset Q}\mathbb E_\nu O_a
                            -\mathbb E_0 O\right|
  \ \le\ C_h |z|+\frac{D^3}{|z|}
   \left[P_{N,n}(0)-P_{N,n}(t)
       -\frac{\log\mathbb E_t e^{tT_N(\mathbf1_Q)/(2e)}}{|Q|}\right].
 \end{aligned}                                                       \tag{3}
$$
固定 $Q,z$ 后先送周期及 $N$，括号中各项按[局部热源](../gauge/thermal.md#从压强到全部紧支窗)取任一聚点。再送 $Q$ 线度趋于无穷，括号由[耗尽压强](../gauge/limit.md#结论)趋零。可在任一固定的层子列共同抽取全部所用 $Q$ 的热指数。若取上极限的子列随 $Q$ 改变，对非例外质量可固定在[唯一联合真空](../gauge/unique.md#结论)上。下文只在压强可微且非例外的 $t$ 用 (3)。再送 $z\to0$，得盒平均差为零的极限。没有要求 $\mathbb E_0 O$ 自身先收敛。

## 从盒平均到原位置

取 $Q$ 边长约为 $L/3$。将 $q$ 与其原有的 $D$ 盒一同搬入每只 $D_a\subset Q$，记为 $q_a$。若需对镜像同时反转所有电荷，因共轭对称，配分比也不变。每只 $D_a$ 的局部读数支撑及所需余地全在零增量区，故 (1) 的[有限层比较](readout.md#结论)逐盒给
$$
       \mathcal R_{\nu,N}(q_a)
                      \le e^{C\eta_h}\mathbb E_\nu O_a .
$$
将各份质量表搬回原位置。在 $L$ 足够大时搬回的 $Q$ 全都包含在 $Q_L$ 中，故搬回的表逐站大于等于 $\nu_L$。由[带荷的径向符号](../lattice/pressure.md#两个物质参数的符号)，
$$
        \mathcal R_{0,N}(q)\le\mathcal R_{\nu_L,N}(q)
        \le\frac1k\sum_{D_a\subset Q}\mathcal R_{\nu,N}(q_a)
        \le e^{C\eta_h}\frac1k\sum_{D_a\subset Q}\mathbb E_\nu O_a .
$$
原点读数同样满足 $\mathbb E_0 O\le e^{C\eta_h}\mathcal R_{0,N}(q)$。用 (3) 及 (2) 的[一致下界](readout.md#外部任意有界正质量)，得 (1) 中比值上极限至多 $e^{C'\eta_h}$。最后令 $h\to\infty$。任意 $t\ge0$ 时将外部质量换成一个更大的压强可微且全部层非例外的值，仍由单调性夹住。这就证明 (1)。同样允许把零增量区中的任意部分改成 $[0,t]$ 内的值，只要其中仍含一只以原位置为中心、线度趋于无穷的零增量立方。
