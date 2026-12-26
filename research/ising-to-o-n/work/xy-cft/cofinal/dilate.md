# 物理空间沿磁场轨道的正伸缩酉

**研究推导，待复核。** 在[磁聚点的规范物理空间](intrinsic.md)上，沿用[磁空间的长度换元](../fixed/envelope.md#格距变化的酉)，$P_s=S_sP$，$s$ 为对数伸缩量。以下对每个聚点成立，最后一节才假设 $P$ 伸缩不动，例如已知 W。

## 共同的换元

对 $\lambda>0$ 有一份保持真空和真面非负锥的酉
$$
             L_\lambda^P:\mathcal K_0(P)\longrightarrow
                                \mathcal K_0(P_{-\log\lambda})
$$
满足
$$
 \boxed{\begin{aligned}
     L_\lambda^P J_P&=J_{P_{-\log\lambda}}D_\lambda^P,\\
     L_\lambda^P \mathcal R_P(O)(L_\lambda^P)^*
                        &=\mathcal R_{P_{-\log\lambda}}(\lambda O),\\
     L_\lambda^P U_P(t,x)(L_\lambda^P)^*
                        &=U_{P_{-\log\lambda}}(\lambda t,\lambda x),\\
     L_\lambda^P R_P(\theta)(L_\lambda^P)^*
                        &=R_{P_{-\log\lambda}}(\theta),\\
     L_\mu^{P_{-\log\lambda}}L_\lambda^P&=L_{\mu\lambda}^P .
 \end{aligned}}                                                      \tag{1}
$$
平面上的有界物理支撑磁乘子也依 $D_\lambda^P$ 交织。特别物理互信息、任意开放支撑生成的试验及其共同平移随同换元。每个起点的轴楔模群亦以同一推进参数交织。

取实现 $P$ 的一列格距 $a$，在**同一张原格**改用 $\lambda a$。这在磁向量上恰为所引 $D_\lambda^P$ 的变换，格点支撑按物理长度乘 $\lambda$。全部有限物理能量闭包不变，物理能量乘 $1/\lambda$，故真空生成空间相同；其局域读数是同一列原格量子算子，区域改为 $\lambda O$。正锥是同一份真面非负锥。若只用格距倒数为整数的列，可取最近整数，固定格点支撑的归属只在边界上有误差，对定义局部网的紧内生成元不变。对开区域及相应磁角记录的任意严格增厚，移回后仍有严格增厚。故原格恒等给所有交织，空间旋转还可用[正的实现唯一性](polar.md#取正的实现)。在两端接上[同一磁聚点不同实现的规范酉](intrinsic.md#用同一对参考孔)，得到 (1)。保正锥及全部有界物理支撑磁乘子的作用唯一确定这份酉，故没有实现选择的依赖，并给出复合律。

## 不动场上的强连续性

若 $P_s=P$ 对所有 $s$，(1) 给同一物理空间的乘法群表示。先对任一有界框内的磁乘子 $M_h$，有
$$
      \alpha_\lambda(M_h):=L_\lambda M_h L_\lambda^*
                                      =M_{D_\lambda h} .
$$
在 $\lambda$ 局限于紧正区间时，右端保持在固定有界框，且对真空的作用强连续。这是磁缩放在连续正时间磁准备上的换元和范数连续性，再用磁空间的稠密性。故由[固定漏片上的真空分离](open.md#一个共同的小开盒)得 $\alpha_\lambda(M_h)$ 强星连续。

给出由乘子推广到全空间时的一步。用[两孔坐标](../armmotion/product.md#坐标)把 $\mathcal K_0$ 识成可分概率空间的 $L^2(q)$，全乘子为 $\mathcal D$。对 $\mathcal D$ 中任意 $B$，$\lambda\mapsto\alpha_\lambda(B)$ 强星可测。事实上先取有限和与积，再用 Kaplansky 稠密性在有界球的可度量强星拓扑中取序列极限。每个固定 $\lambda$ 的共轭都保持这种极限。

记 $\psi_\lambda=L_\lambda 1\ge0$，$1$ 是这里的常函数，未必是真空。对每个事件 $E$，
$$
       \int_E\psi_\lambda^2\,dq
                         =\langle1,\alpha_{1/\lambda}(1_E)1\rangle
$$
可测。取生成事件域的一列递增有限分箱，依次把 $\psi_\lambda^2$ 换成分箱条件平均，再取非负平方根。每一份都是可测的 $L^2$ 向量，按条件平均的一阶收敛和平方根不等式强趋 $\psi_\lambda$。故 $\lambda\mapsto L_\lambda f=\alpha_\lambda(M_f)\psi_\lambda$ 对有界 $f$ 强可测，继而对全空间亦然。

写 $s=\log\lambda$。对任意连续紧支函数 $g$、物理向量 $v$，$\int g(s)L_{e^s}v\,ds$ 是群的强连续向量，由平移 $g$ 的一阶连续性即可。此类向量张成稠密，因为同它们全正交的向量同任一可数稠密表在几乎每个共同 $s$ 的酉像都正交。故群在全空间强连续。若只在某个非零周期循环，(1) 仍在该点给对应离散伸缩；这里没有将其扩成该场的连续群。
