# 随机打开远处实源的单胞检验方案

**中断稿，仅有试验定义。** 用[实际壁的截取](detour.md)把反射阵列限制到每边 $O(R^2)$ 枚胞。以下再换成共同的外部实源，只比较一枚未加源胞中的有界读数。全部读数在连续欧氏真空中计算。不假设规范侧有统一的低能态上界，仍未由固定窗的真空匹配证明下文的外源检验。

## 记号

用[连续单侧 GG 的真磁通](../failure/fold.md#任意长方体胞) $Z_R(v)=R^{-1}J(v(\cdot/R))$，以 $\mathrm G$ 标记。$\mathrm X$ 表[尺度不变的临界 XY](../insertion/vector.md#任意方向长波测试的各向同性上界)，按 $X(v)$ 读同一窗。两者均用无偏整空间真空。$v$ 是光滑实向量窗，紧支在单位开胞内。其轴向量镜射到指标 $i$ 的胞后记为 $v_i$。在 $\Lambda=\{0,\ldots,D-1\}^3$，$n=D^3$，$D$ 为二幂，写
$$
 V_i^{\mathrm G}=Z_R(v_i),\qquad V_i^{\mathrm X}=X(v_i),\qquad
 Z_{\mathrm a}(S)=\log E_{\mathrm a}\exp\sum_{j\in S} V_j^{\mathrm a}
         \quad(\mathrm a=\mathrm G,\mathrm X).
$$
用 $E_{\mathrm a,S}$ 表按该实指数乘入后重新归一。所用的 $\mathrm G$ 阵列有 $n^{-1}Z_{\mathrm G}(\Lambda)=P_{R,D}(v)$，其无限阵列上确界为 $C_R(v)$。

在全部位置均匀抽 $i$，保持 $i$ 无源。给每个 $j\ne i$ 以概率 $p$ 独立加上 $v_j$，打开的指标组成 $S$。记此抽样的平均为 $\langle\cdot\rangle_p$，两模型共用同一批位置和开关。取一枚有界连续函数
$$
         f_T(x)=\exp\{\min(T,\max(-T,x))-T\},
                    \qquad e^{-2T}\le f_T\le1 .
$$
定义
$$
   L_{\mathrm a,T}(p)=
       \left\langle\log E_{\mathrm a,S} f_T(V_i^{\mathrm a})
                                             \right\rangle_p .
$$
每次只取一枚固定胞的测量，平移回原点后还可按该方向的整体镜射把它恢复为同一枚 $v$。所有外源和该测量的支撑有共同的正距。

## 尚未接通的估计

原计划把平均对数矩按开启概率 $p$ 微分，用随机一胞的对数增量比较两个模型。需要控制外源存在时读数的截断误差，特别是随 $R$ 增长的阵列上的一致性。没有从无源真空的固定窗收敛得到这一点。本页不作为压强上界的证明。
