# 单点势区间的硬端及两种真实增量

**研究证明候选，待复核。** 用[固定两块键强的假设 (B)](site.md)。本页先把硬端、整层和两端检验接到该参数族，推出 (B) 不成立。因此对 $N=3,4$，有下列三项的完全等价
$$
 \boxed{\begin{aligned}
       &\beta\in\mathcal D_N\\
    \Longleftrightarrow\
       &\mathcal M(\beta+s,\beta,0,0)>0\quad\forall s>0\\
    \Longleftrightarrow\
       &\mathcal M(\beta,\beta,u,0)>0\quad\forall u>0 .
 \end{aligned}}                                                     \tag{1}
$$
结合[被动减键判据](plane.md)得到第四种表述。包括右侧没有其它发散点的情形。

## 改点数的单点版本

固定 $0<u<u'<u_*$。$A$ 钉活动方向 $X$，$U$ 为与它正距的一组待比较点。只在 $U$ 增加单点易面 $t\in[0,u'-u]$，写 $p_t$ 为边缘密度，$\lambda_t^A,\lambda_t$ 为有钉和无钉表。单点先验先取球面概率，不含易面。则
$$
            \partial_t\log p_t(X_A)
                   =\sum_{i\in U}(\lambda_t^A-\lambda_t)a_i ,
       \qquad p_t(X_A)\le p_t(X_A\mid X_U)=p_0(X_A\mid X_U).
$$
前一项精确相等，因为改动点不接触 $A$。后一项用活动同向正关联，给定 $U$ 后单点势为常数。故由[有序最大耦合](../enhancement/band.md#只付同阶的对数)及[硬端改点数的拼接](../passage/price.md#一个共同的耦合)，有 $a$ 在 $u$ 处钉 $A$、$a'$ 在 $u'$ 处全图无钉的共同实现满足
$$
        E\#\{i\in U:a_i>a'_i\}\le
              \frac C{u'-u}\log
               \frac{p_0(X_A\mid X_U)}{p_0(X_A)}
               \le \frac{C'}{u'-u} T_u(A,U).                       \tag{2}
$$

说明末步及不同轴钉扎。$u_i a_i$ 写成 $-u_i|Q_i|^2$ 加常数，故[纯角乘积](../passage/angle.md#纯角比较)在非均匀 $u_i\ge0$ 下成立。[改钉轴](../passage/angle.md#三四分量下改变被钉的轴)中，给定 $(Y,Z)$ 块长度平方 $b_i$ 后新增 $u_i b_i\cos(2\theta_i)/2$，另一块取 $u_i(1-b_i)\cos(2\phi_i)/2$，另有常数 $u_i/2$。原比较中关于 $b_i$ 的第一块对数导数多出的余弦同样由全对齐比较控制，另一块对 $X$ 正场的比较保持。故正交硬端压强、单侧删图、活动端曲率分片保持。此处第二谐波只出现在换块的证明内，实际活动角图仍是普通圆周。若取有场单点为参考先验，钉扎的各自密度多出常数，所有密度交比不变。

在[硬端等分](../passage/relay.md#曲率的分片和等分)的中间环直接用 (2)。原先为改变被动边而多取的端点邻居已不需要。中间小盒上的条件角曲率单调，改一处按有界度支付。选择足够多固定段等分后，真实 $H_u$ 的历史最大值仍由常数加更小尺度 $u'$ 的原表曲率上盖。由[大一档参数下的原表标准柱](site.md#取到好参数的步骤)得
$$
                       \sup_R H_u(R)<\infty .
$$
取 $u'$ 好参数即够，下端可到零。对[真实串联](../passage/chain.md)和[小接线](../passage/wire.md)还可取 $u$ 自身是好参数，此时根本不必将后一项再传到零。若向下传递，活动角谐波是给定表后非降的读数，有硬端时仍按 (1) 的表序增加。

## 真实改图与体积倒数

[被动厚层截断](../passage/belt.md)的弱轴有固定键隙 $J-\beta$。[局部角配分的反向删边](../flat/reverse.md)是同一张表的角图比较。两步均在[单点参数的角输入](site.md)下成立。对[真实下端的增压](../shield/volume.md#下端图中的小场响应) $B_R$，给 $Z$ 正外界，单点势导数直接是
$$
                  \partial_u B_R=\sum_{i\in Q_R}
                                (E_{-,h}-E_-)a_i\ge0.
$$
边界场强固定为 $\beta$。原文对 $\partial_u\log(1+B_R)$ 积分、在有限场网格选参数的步骤不变。另一侧硬端磁化用真实环带、原表接线及[两真臂定标](../passage/scale.md#结论)。故两个表极端的中心差为 $O(R^{-3}\log^C R)$，对任意固定中性词用同一局部替换。远壁条件对数密度在比较两种半径极端时，新增的当地势完全相消，[整盒相对熵](../shield/radial.md)保留。

由此可逐段应用[被动硬端混合代价](../relay/price.md)、[真实单镜传递](../relay/mirror.md)及[真球强记录](../relay/strong.md)。这些步骤使用的比较只涉及已说明的硬端比、角图和表耦合。若换成张量基下的正转移，单点参考改为
$$
                    dm_u(s)=c_u^{-1} e^{u|P|^2}dm(s).
$$
它有满支撑且密度光滑、上下有正界。层内外的 DLR 比值用此先验，边的实 Gram 向量及整数切口不变。[热迹](thermal.md)中三维压强只平移 $\log c_u$，端板两周期按同一参考，(2)–(4) 的比值无新常数。正则盖的排序按同一个单点先验适用，锥角双盖两张图在钉扎后仍恰好相同。短时间秩界的多项式在 $L^2(m_u)$ 稠密，单点平方根波函数仍有同一指数展开。故[整面](layer.md)、[传播](plate.md)和[正距核性](rank.md)成立。

## 两种检验的共同应用

以上使用正长度 $u$ 区间的地方已经完成。余下只在同一好参数作图。

* [真实磁得分](../flat/jet.md)与[双网](../enhancement/wave.md)从给定表的报告、全表集中和局部反向删图出发。改参数前后的角作用相同，所有正热隙仍由真实模型给出。故保留[应力](../flat/shear.md)、[归一磁流](orbit.md)及[迹的两向判据](trace.md)。
* [同表薄面](../flat/surface.md)、[全自旋条件信息](../flat/cmi.md)的两组对比只留表的远端变化和被动指数尾，主项由定表角图分解。高斯报告的作用只读实际自旋。条件于报告或预读时，单点势仍为正易面，涉及任意有号垂直场的配对上盖写成 $-u|Q|^2$，正交分块使用上文的二次余弦。因此[量子整面标签](../flat/label.md)及[网协变](../flat/rotation.md)所需分隔仍成立。此后的[熵输入 L、R、S](plane.md#三项熵输入及两端共形)只用单点熵、分离信息、传播和有限矩阵实现，故有[两端共形](limit.md)。
* [固定词的预测](../enhancement/anchor.md#固定中性词)所用体积倒数上盖已在[单点微分](site.md#取到好参数的步骤)取得。[真实两副本同步正核](../enhancement/duet.md)中的增量 $u_i(a_i+a'_i)$ 在每对大小固定后是正的公共权，故保持所有行列式的符号。[有限能带和定号](../enhancement/crest.md)及[向量消去](../enhancement/rudder.md)只读这项正性、角比较、球上强收敛和磁矩。最后[峰值反证](../enhancement/estuary.md)使用的真模型输入也全部在同一好参数得到。于是 (B) 与两端共形矛盾。

## 返回原温

若 $\beta\in\mathcal D_4$ 而对某 $s>0$ 有 $\mathcal M(\beta+s,\beta,0,0)=0$，取 $J=\beta+s/2$。[活动增键比较 (2)](../stream/cone.md#在各条参数路线上读出磁化)给出某个 $u_*>0$ 的 (B)，矛盾。若对某单点势无序，也由同一比较给某个小增键无序。反向用[可和区稳定性](../disorder/stable.md)。三分量已在[被动减键判据](plane.md)中取得，故 (1) 成立。特别在[边界记号](../approach/gate.md)中
$$
       \{\kappa:Q_0(\kappa)=0\}=\mathcal D_N,\qquad
       Q_h(\kappa)\downarrow0\ (h\downarrow0)
                        \quad\text{在 }\mathcal D_N\text{ 上}.
$$
末式用[带右余量的撤场](../stream/front.md#已有活动磁化时的定量撤场)，在任意紧的发散点集合上一致。下面给出一个不需斜率一致上界的处理。

对紧集 $K\subset\mathcal D_N$ 取有限个宽度小于 $\epsilon/2$ 的闭区间覆盖。每片与 $K$ 相交时取其中最大点 $\kappa_j$，在各点令 $Q_h(\kappa_j)<\epsilon/2$。由 $A_h$ 单调，片中较小的 $\kappa$ 满足 $Q_h(\kappa)\le Q_h(\kappa_j)+\kappa_j-\kappa<\epsilon$。此项一致趋零本身没有给到 $O(h)$。
