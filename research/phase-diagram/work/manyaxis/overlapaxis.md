# 两个副本重复读出同一份支集，无向轴抽样可到 0.485 次幂

**研究推导，待复核。** 使用[易平面压强](../centerstep/join.md)、[重复荷与真实二次测试](../centerstep/repeat.md)、[两个副本的频率分解](../response/entropy.md)、[按支集的整行估计](orderedrow.md)及[支集总量传至熵](axispressure.md)。高斯版另用[弱报告](weakreport.md)。这里直接用先前已有的二次和四次谐波增压，因此比[只由磁压强出发](axisgain.md)的幂更强。

三维最近邻，$m_*(\beta)=0$，$N\ge4$。置
$$
    a_*=\frac{62}{321},\qquad e_*=\frac52a_*-3a_*^2,\qquad
            \gamma_*=\frac{2+e_*}{3(2-e_*)}=0.4851393\ldots
$$
对于任意 $0<\gamma<\gamma_*$，给 $n$ 点 $S$ 上逐点偶的独立报告，允许原样读出无向轴或平面长度。若各处独立以 $U/n$ 的概率报告，或者均匀取固定 $U$ 个位置，则
$$
 \boxed{\qquad
             E_A D(\nu_{Y_A}\Vert\mu_{Y_A})
                          \le C_\gamma U n^{-\gamma}D(\nu\Vert\mu).
        \qquad}                                                     \tag{1}
$$
若改为对全表上每个点的偶信号作精度 $t$ 的高斯观测，按[弱报告 (1)](weakreport.md#结论)的归一及允许的读法，右端系数换成 $C_\gamma t n^{1-\gamma}$。上述两式都允许任意输入改权，也适用于标签互信息及最大相关的平方。

## 四次以上只损失次数的多项式

取 $a<a_*$ 充分接近端点，$e=5a/2-3a^2$，$r=1/(1-e)$。两根轴组成 $z=X+\mathrm i W$，写 $F_k=\operatorname{Re}z^k$。以 $P_L(g)$ 表偶周期体积 $V=L^3$ 上 $\log\mu_L\exp(\sum_i g(s_i))/V$，$P$ 为其极限。则
$$
                 P(tF_k)\le C(k^5 |t|)^r,\qquad k\ge4 .            \tag{2}
$$
确实把 $F_k$ 的指数逐项按正负字符展开。对给定 $m$ 个标签的正负方向，$c_k$ 记所有标签都取 $k$ 次幂的乘积矩，允许重合。由[重复荷 (1)](../centerstep/repeat.md#有限图的标签)，$k>4$ 时
$$
          c_k\le c_k^{4/k}\le[(k+1)\tbinom{k}{4}]^m c_4 ,
$$
首步只用 $0\le c_k\le1$。所以 $P_L(t F_k)\le P_L(Ck^5 |t| F_4)$，取极限用[四次谐波压强](../response/entropy.md#四次谐波及定心参数)得 (2)，大参数直接用有界性。另对两份独立原态，仍以 $P$ 记两副本的增压，则
$$
                      P(t F_2 F_2')\le C |t|^r .                  \tag{3}
$$
这正是[两副本 (1)](../response/entropy.md)，输入 $F_2$ 的幂由[二次测试分解](../centerstep/repeat.md#四次谐波)、[接合 (1)](../centerstep/join.md)给出，零和高斯界来自[酉伸缩](../center/dilate.md)。两份 $F_2$ 的坐标轴可独立选。

## 同支集的平方

取一根固定轴 $X$ 及小常数 $\delta>0$。设
$$
     D_*(s)=\sum_{l\ge1}\delta^{2l} P_{2l}(X),\qquad
      P_{k}(X)=E_{u\perp X}\operatorname{Re}(X+\mathrm i u\cdot s)^k ,
$$
其中 $u$ 为与该轴垂直的均匀单位方向，此处 $P_k(X)$ 表归一化轴对称谐波。写 $D_*=D_2+H$，$D_2$ 是第一项。由 Jensen 及 (2)，$P(t H)\le C |t|^r$。具体先用有限项，把 $\delta^{2l}(2l)^5$ 归一作为权重，并在每一项内再对 $u$ 平均，此时 (2) 的次数损失已经由权重付出。因和一致收敛即可取极限。由单点棋盘对任意有限实表 $w_i$，
$$
                     \log\mu\exp(\sum_i w_i H_i)\le C\sum_i |w_i|^r .
$$
由 (3) 对两份 $D_2$ 用 Jensen 和两副本同一棋盘也有相同上界。现在
$$
                  D_* D_*'=D_2 D_2'+ H D_*'+ D_2 H' .
$$
余下两项各先固定不读 $H$ 的副本，所余表是有界系数乘原表。用 Hölder 合并得到
$$
             \log(\mu\otimes\mu)\exp\left(t\sum_{i\in S}
                          D_*(s_i)D_*(s_i')\right)\le C n |t|^r.    \tag{4}
$$

记 $H_E$ 为联合密度在每处都只保留正偶阶后的二阶范数，$d_E=\mu\prod_{i\in E}D_*(s_i)$。按[任意次数的收集](axispressure.md#用一个光滑函数收集全部高阶项)，保留所有正偶阶即得
$$
                     H_E\le C_\theta^{|E|} d_E^{1-\theta},
                                         \qquad 0<\theta<1 .
$$
(4) 的指数展开中每份位置词都取平方，重复位置项同样非负。于是只留 $m$ 个不同位置，取 $t=(m/n)^{1/r}$，
$$
                    \sum_{|E|=m}d_E^2\le[C(n/m)^{1-e}]^m .
$$
对 $d_E^{2(1-\theta)}$ 用 Hölder 得
$$
       \left(\sum_{|E|=m}H_E^2\right)^{1/m}
          \le C_\theta\min\big\{\sqrt{n/m}+m n^{1/3},\ (n/m)^{1-e(1-\theta)}
                            \big\}.
$$
第一项由[随机排序 (3)](orderedrow.md#随机排序)。在[两个阶数范围](axispressure.md#两个阶数范围)的交点估计中取 $b=e(1-\theta)$，则 $4(1-b)/(3(2-b))$ 趋于 $1-\gamma_*>1/2$。故该上界至多 $C_\gamma n^{1-\gamma}$，选 $a,\theta$ 后常数固定。由逐点偶报告只保留正偶阶，原来的分批熵证明和高斯证明均可直接使用，得结论。
