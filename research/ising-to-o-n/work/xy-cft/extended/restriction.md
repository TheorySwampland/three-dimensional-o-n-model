# 次于分位数增长的原格输入看不见底能低于三的额外荷

**研究推导，待复核。** 取[实际访问上的中位数增长](median.md#真实格点上的一列标记)的 $P,I_j$，选任意 $t_j\in I_j$，$T_j=r_j-t_j\to\infty$。记 $R_j=e^{t_j}$，$\mathcal G_P$ 为[物理紧交换群](../comparison/symmetry.md)，$d_\chi$ 为各荷的最低径向能量，$Q_\chi$ 是整份荷的投影。以下不假定低层完备。因[完整热迹](../copy/purity.md)，底能至三的荷只有有限枚。

## 结论

取 $\lambda>0$，小于全部 $d_\chi<3,\chi\ne1$ 的[中位数指数](median.md#真实格点上的一列标记)，无此荷时任取。给支在 $Q_{R_j}$ 的实际有界读数 $X_j$，要求
$$
  \limsup_j m_{R_j}(X_j)<\infty,\qquad
   \limsup_j T_j^{-1}\log^+\|X_j\|_\infty <\lambda .
                                                                    \tag{1}
$$
在这份实际极限的半径 $L_0$ 球面取[完整径向向量 (5)](filter.md#厚壁插入和外端梯度)，$L_0$ 足够大固定。则在每份超滤上有
$$
 \boxed{\qquad
        Q_\chi x(X)=0\quad(\chi\ne1,\ d_\chi<3).
       \qquad}                                                      \tag{2}
$$
这是**整个扇区**，包括其中的高于三的能级。上确界可改为在四倍自由盒下 $\|X_j\|_{L^2}$ 的条件，只需将允许的指数缩至 $\lambda/2$。确实截幅在 $e^{\lambda' T_j}$，取 $\lambda'<\lambda$ 严格大于所给二阶增长率的两倍，$m_{R_j}$ 中的损失趋零，因预测的条件核相同。也可只对壁预测要求同一二阶上盖。

## 优先取最低的非磁能量

先将 $X_j$ 换成在当前壁上的预测。所有更远镜面的向量完全不变，故球面向量也不变。再按实虚部及正负部分分成至多四个非负壁读数，每一份仍有 (1) 的两项上盖。只须对一份 $X_j\ge0$ 作证。

由[完整球面正锥 (1)](../pairball/shell.md#结论)，可取 $L_0$ 使 $x=x(X)\ge0$。这里亦可在负时间按该页取值后作时间反射共轭。由[每荷的严格正单重底态](../fixed/cone.md#径向热步与单重底层)，每个非零 $Q_\chi x$ 必有
$$
                   \langle v_\chi,x\rangle>0 .
$$
因此若 (2) 失败，可取最低有质量的非磁底能 $d<3$。令 $\mathcal J$ 是底能为 $d$ 且有正质量的非磁荷全体，记 $a_\chi=L_0^d\langle v_\chi,x\rangle>0$。

选一份在当前单位 $1/4$ 球内有界的固定磁柱组合 $U_j$，其球面向量在 $[0,d]$ 的磁投影恰等于 $x$ 的对应部分。确实开球内磁词在磁球面张成稠密子空间，见[磁模板选基](../copy/filter.md#磁模板对一份球面带的近似)，在有限维带上可以先换小窗再换成有界连续柱保持满秩。逐格读同一组合的反射向量在磁空间，由固定有界柱的 Gram 收敛即得。因此 $U$ 没有任何非磁分量。可取实读数，因为要消去的是实球面态的磁部分，亦可直接用复读数。置 $W_j=X_j-U_j$。则
$$
     x(W)=L_0^{-d}\sum_{\chi\in\mathcal J} a_\chi v_\chi+y,
         \qquad y=\mathbf1_{[d+\alpha,\infty)}(D)y
                                                                    \tag{3}
$$
对某个 $0<\alpha\le1$，由谱离散性。这里有界磁柱的高度可以依赖于所取超滤，仍不改变 (1)。

## 在远处一张壁上逼近正底标记之和

使用物理长度单位 $R_j$。对任意固定 $s$ 足够大，记 $S_s$ 为半径 $sR_j$ 的格壁。令 $F_{\chi,s}$ 为从该单位的正底点制备得到的[标准壁振幅](../pairball/wall.md#两端)，相位朝向按 $\Psi$ 的右槽确定。则依次取格长极限、缩点极限后，
$$
     \boxed{\qquad
       \lim m_{sR_j}\!\left(s^d W_j-
                 \sum_{\chi\in\mathcal J}a_\chi F_{\chi,s}\right)
                           \le C_W s^{-\alpha}.
          \qquad}                                                  \tag{4}
$$
右端常数不随 $s$ 改变。

确实在原点减去各份真实正底点的近似 $Z_{\chi,\epsilon}$，其在当前单位的一份固定壁上有共同 $m$ 上盖，见[正制备的自由预测](../fixed/bright.md#各个物理荷的真壁读数)。由 (3) 与完整径向展开，在每个 $h\ge L_0$ 上，
$$
        \lim\left\|\Psi_h\!\left(W_j-
                 \sum_\chi a_\chi Z_{\chi,\epsilon}\right)\right\|
                                  \le C_W h^{-d-\alpha}.
$$
主项逐一相消是因为正底点的真空向量恰为 $h^{-d} L_{2h} e^{-C_{\rm p}}v_\chi$。在固定 $s$ 上可先取达到最大值的镜距子列再过极限，半距热步给紧段上一致性。用[任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)，从 $L_0$ 壁起取幂六，得到 $m_{sR_j}$ 上盖 $C_W s^{-d-\alpha}$。换成壁预测后乘 $s^d$ 即得 (4)。

## 超过实际高度的正质量

固定任一 $\chi\in\mathcal J$。对充分大的 $j$，$t_j+\log s$ 仍在段内。在这一时刻以自身单位取同样的[实际标记](median.md#真实格点上的一列标记)，用 $\widehat F_{\chi,s},\widehat G_{\chi,s},\widehat\mu_{\chi,s}$ 表示。按[实际标记比较 (2)](median.md#同一份访问中的任意两个固定倍率)，(4) 仍可把全部 $F_{\chi,s}$ 换成 $\widehat F_{\chi,s}$。又有 $\widehat G_{\chi,s}\le C_\chi u_s$，这里的常数只在自己的单位取，**不依赖** $s$，$u_s$ 为外删密度。实格壁位置始终用原格长乘相对半径再统一取整。以上均先固定 $s$ 后用迭代超滤比较，允许同时记录有限多枚荷。

令 $W'_s=s^d E_p[W_j\mid S_s]$。因为 (1)，取稍大的 $\lambda'<\lambda$，对固定 $s$ 有 $\|W'_s\|_\infty\le e^{\lambda' T_j}$，在充分晚的格上成立。另一面，[真实中位数 (1)](median.md#真实格点上的一列标记)在同一壁给 $m_\chi(t_j+\log s)\ge c_\chi e^{\omega_\chi(T_j-\log s)}$。因此在迭代超滤大集合上，
$$
    m_\chi(t_j+\log s)> 2 e^{\lambda' T_j}/a_\chi,\qquad
    \widehat\mu_{\chi,s}
       \{\widehat F_{\chi,s}>2e^{\lambda' T_j}/a_\chi\}\ge0.45.
$$
这个事件上，
$$
    \tfrac12 a_\chi\widehat F_{\chi,s}
        \le\left| W'_s-\sum_{\psi\in\mathcal J}a_\psi\widehat F_{\psi,s}\right|
$$
因为全部系数和振幅非负。乘 $\widehat G_{\chi,s}$ 积分并用 (4) 得
$0.225 a_\chi\le C_\chi C_W s^{-\alpha}$。取 $s$ 充分大即矛盾。无需控制其余时刻振幅在中位数以下的尾，也未假定任何低能态有共同的逐格上确界。
