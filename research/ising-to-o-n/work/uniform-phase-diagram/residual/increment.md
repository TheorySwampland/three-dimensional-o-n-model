# 有限环占用的独立剂量增量

在[逐圈删除](dose.md)的有序点，任意 $2\le N<\infty$。仍用 $R^{-2}$ 格步时间、空间除以 $R$。定义无根布朗环的占用测度强度
$$
   \mathcal L_a(F)=\int_{\mathbb R^3} dx\int_0^\infty
        \frac{e^{-a t}p_t(x,x)}t\,
           \mathbb E_{x,x}^{t} F\!\left(\int_0^t\delta_{B_u}\,du\right)dt ,
$$
其中 $p_t$ 是 $D\Delta$ 的热核，$\mathbb E_{x,x}^{t}$ 是对应的时长 $t$ 布朗桥。写 $\ell$ 为正测度变量。下文为研究推导，待复核。

## 结论

给强度如下的 Poisson 点过程，每个点记为 $(s,\ell)$，
$$
                \frac N2\,ds\,\ell(v)e^{-s\ell(v)}
                                                  \mathcal L_a(d\ell).
                                                                    \tag{1}
$$
记 $L^*_s$ 为截至剂量 $s$ 累加的全部 $\ell$。对任意固定 $0=s_0<s_1<\cdots<s_k=s$，
$$
 \boxed{\quad
      \big((L_{s_j})_{1\le j\le k}, Z_s\big)
                              \ \Longrightarrow\
      \big((L^*_{s_j})_{1\le j\le k},\Phi_s\big),
             \qquad \Phi_s\ \text{独立于整个右边的占用过程}.
       \quad}                                                        \tag{2}
$$
占用在局部正测度上取模糊拓扑，磁场读任意有限组光滑紧支窗。可加入 $V_s$ 及 $U_R+l_\Gamma$，极限分别为 $W_s$ 和 $-W_s(I\,\cdot)-L^*_s$。保留任一固定有限表 $\Gamma$ 的全部步列，按[条件极限的约定](gaussian.md#结论)有相同的条件期望收敛及全部固定阶矩收敛。这里的独立性针对末图磁场，早先的红图访问会与被删量相关。

已有[用带色增量恢复无色增量](../../non-gaussianity/saturation/loop/process.md#由变差撤去颜色)的证明需要参考占用互相奇异。本页用格步总计数与单轴平方的取等，可在起点就读出整份**无色**跳跃测度的和。

## 一　高斯计算

记 $M_t(f)=\mathbb E \exp(\mathrm i W_t(f I))$。对 $0\le t<s$，
$$
 \frac{M_t(f)}{M_s(f)}
    =\exp\left\{\frac N2\int
        (e^{-t\ell(v)}-e^{-s\ell(v)})(e^{\mathrm i\ell(f)}-1)
                                             \mathcal L_a(d\ell)\right\}.
                                                                    \tag{3}
$$
右边正是时段 $(t,s]$ 的参考增量特征函数。说明收敛与中心化。对 $w\ge0$ 光滑紧支、$j\ge2$，
$$
      \int e^{-t\ell(v)} \ell(w)^j\mathcal L_a(d\ell)
                =(j-1)!\operatorname{Tr}
                         \big[(\sqrt w G^{(t)}\sqrt w)^j\big].       \tag{4}
$$
按时刻排序，选其中一个为起点并循环平移，消去原环的时长分母，再积分各段即可，见[参考圈计算 (3)](../../non-gaussianity/saturation/loop/process.md#一个参考计算)。核在有界集平方可积，故各迹有限。差的第一次也可积，因为 $1-e^{-s\ell(v)}\le s\ell(v)$，用 (4) 的二次即可；这还给出 $L_s^*$ 的局部有限性。首次系数为
$$
   \int (e^{-t\ell(v)}-e^{-s\ell(v)})\ell(f)\mathcal L_a(d\ell)
                           =\operatorname{Tr} f (G^{(t)}-G^{(s)}).
$$
将差写为从 $t$ 到 $s$ 积分，应用 (4) 的极化与预解式导数即可。这一项恰来自 $W_t,W_s$ 使用的共同起始中心。二次以上取 (4)，按实高斯平方的迹展开给 (3)。可先在 $f$ 乘充分小的参数，按 (4) 有近零指数矩，随后由解析唯一性延拓特征函数。各 $M_t$ 不为零，由[平方特征函数](route.md#一保留一条路上的有序积)即知。

## 二　读同一份早期计数

对时段归纳。剂量零见[共同极限](gaussian.md)。设已证至 $t$，加入下一段 $(t,s]$。令 $H$ 为先前各时刻占用读数的有界连续函数，$J$ 为任一磁单项式，写
$$
                     B_t=U_R+l_\Gamma+L_t .
$$
保留给定 $\Gamma$，先对
$$
             \mathbb E_{\Gamma,s}
                   [H e^{-\mathrm i B_t(f)} J(Z_s)]                 \tag{5}
$$
作[删圈与开路交换 (2)](dose.md#一删圈和开路的交换)。对任一同色配对 $\Lambda$，在 $\Gamma+\Lambda$ 的条件律中，指数还缺该表新增的 $l_\Lambda$，故此项等于
$$
   \int e^{-s l_\Lambda(v)+\mathrm i l_\Lambda(f)}
       \mathbb E_{\Gamma+\Lambda,t}
          [H e^{-\mathrm i(U_R+l_{\Gamma+\Lambda}+L_t)(f)}]
                                                 d\Pi_{\Lambda\mid\Gamma}.
$$
按归纳假设及[总计数 (4)](dose.md#二删量的紧性和矩)，内层平均可换为 $(\mathbb E_* H)M_t(f)$，误差在 $\Pi_\Gamma$ 的一次范数趋零。每对再用[条件占用极限](route.md#二时长和各阶矩)，(5) 遂趋于
$$
                     (\mathbb E_*H) M_t(f)\,\mathcal G_{s,f}(J),     \tag{6}
$$
这里 $\mathcal G_{s,f}$ 是按复协方差
$$
               \frac{m^2}{2d}(-D\Delta+a+s v-\mathrm i f)^{-1}
$$
逐轴作 Wick 配对的多项式泛函。积分只需局部预解式，$a=0$ 时亦由布朗端窗总质量支配。

另一方面，取任何共同极限，以 $\Delta L$ 表新时段的占用，以 $\Psi$ 表末图磁场。由[平方与计数的共同极限 (1)](dose.md)，$\Psi$ 有 $\Phi_s$ 律，(5) 的极限为
$$
        \mathbb E\big[H e^{\mathrm i\Delta L(f)}
                  e^{\mathrm i W_s(fI;\Psi)} J(\Psi)\big].
$$
可在所有变量上先选可数确定窗，包括需要的平方逼近。这里先写 $\Gamma$ 平均后的概率版本，下面说明如何传到条件期望。由同一份高斯场作平方倾斜，
$$
    M_s(f)\mathcal G_{s,f}(J)
           =\mathbb E[e^{\mathrm i W_s(fI;\Phi_s)} J(\Phi_s)] .
$$
所以比较 (6)，由于有限磁窗多项式在整份高斯场的二阶空间稠密，可直接消去模一的 $e^{\mathrm i W_s(fI;\Psi)}$。即对任一有界可测磁测试 $Q$，
$$
      \mathbb E[H e^{\mathrm i\Delta L(f)}Q(\Psi)]
           =(\mathbb E_*H)\frac{M_t(f)}{M_s(f)}
                                           \mathbb E Q(\Phi_s).
$$
这一步只用了同一份极限场给出的平方，无须对格点实二次指数取极限。由 (3) 得到本段的独立性和联合律。

## 三　对已给路径的一致性

以上可始终乘任意 $0\le A_R(\Gamma)\le1$，沿 $\int A_R\,d\Pi_\Gamma$ 收敛的子列进行。质量为零时有界测试直接成立，质量为正时除去质量，前节正是相应的概率论证。(5) 至 (6) 的误差由给定旧桥表的条件估计控制，即使新开任意固定条桥仍适用。所有测度坐标在紧区内受[删量矩 (3)](dose.md)控制，故联合紧。极限与 $A_R$ 的具体选法无关，于是取误差符号正负部得一次范数版本，再用任意高阶矩插值。正测度以可数个紧支光滑窗确定。加入 $V_s,U_R+l_\Gamma$ 再用一次[共同极限](dose.md)的磁多项式逼近及 (4) 即可。证毕。
