# 任意横截面的白报告弱测量主项

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的非零全格距磁极限 W，实分量二点 $G(x-y)I_2$，$G(x)=|x|^{-q}$，$1<q=2\Delta<3/2$。由[白报告板](sheet.md)和[近对扣除](polymer.md)取得以下估计。全程不加柱曲率和单盒恢复。

## 结论

$S=[0,L]^2\times[0,1]$，$L\ge1$，$v=L^2$。令 $\mathcal C$ 为 $L^2(S;\mathbb R^2)$ 上核 $G(x-y)I_2$ 的积分算子。独立标准白噪声 $W_0$，读 $Y=\sqrt\lambda\,\Phi+W_0$ 在 $S$ 中的全部坐标，$0<\lambda\le1$。令 $\gamma$ 为纯噪声，$\Gamma_\lambda$ 为同协方差高斯，即均值零且协方差 $I+\lambda\mathcal C$。有固定 $\epsilon>0$，对每个 $L,\lambda$ 一致有
$$
 \boxed{\qquad
 \begin{aligned}
        D_{\rm KL}(\mathcal L(Y)\Vert\Gamma_\lambda)
                       &\le C v\lambda^{2+\epsilon},\\
        D_{\rm KL}(\mathcal L(Y)\Vert\gamma)
                       &=\tfrac14\lambda^2\|\mathcal C\|_{\rm HS}^2
                                      +O(v\lambda^{2+\epsilon}) .
 \end{aligned}
 \qquad}                                                            \tag{1}
$$
第一式也适用于任意薄板子集、将信号作任意线性收缩后再加标准白噪声，保留原 $v$。第二式相应使用新信号的协方差算子。

在整张无限板 $S_\infty=\mathbb R^2\times[0,1]$ 上，令 $0\le b\le1$ 为任意确定可测振幅，$M_b$ 为给定 $\sqrt\lambda\, b\Phi+W_0$ 后的预测。可减小 $\epsilon$ 使
$$
    \boxed{\qquad
      \sup_{x\in S_\infty}
        E\left|M_b\Phi(x)-\sqrt\lambda
                     \int_{S_\infty}G(x-y)b(y)W_0(dy)\right|^2
                           \le C\lambda^{1+\epsilon}.
            \qquad}                                                \tag{2}
$$
这里配对的是**真正生成这张表的白噪声**。由 $2<2q<3$，该核在无限板上平方可积。在尺度为 $d\le1$ 的厚板 $S_d=\mathbb R^2\times[0,d]$ 上读单位精度，$M_{d,b}$ 表相应预测，伸缩给
$$
      \sup_{x\in S_d}
       E\left|M_{d,b}\Phi(x)-
                      \int_{S_d} G(x-y)b(y)W_0(dy)\right|^2
                  \le C d^{3-2q+\epsilon(3-q)} .                    \tag{3}
$$
主项本身在读满整板时的二阶矩为 $d^{3-2q}$ 的量级。这里没有先给出整张厚板以外的强度一报告。

## 精度方向的费用

设 $P$ 是 $L^2(S)$ 上有限秩正交投影，允许混合两色。用 $\mathcal E$ 表实际报告相对同协方差高斯的熵，$\mathcal E_P$ 为投影版。令 $m=E[\Phi\mid Y]$。则
$$
          0\le\mathcal E-\mathcal E_P
                 \le \tfrac12\lambda E\|(1-P)m\|_2^2.              \tag{4}
$$
确实，对任意有限表，实际报告相对纯噪声的熵减去同协方差高斯相对纯噪声的熵，恰为 $\mathcal E$，因为两个对数参考之差是二次式。补读正交余量时高斯那一项只增，实际报告相对纯噪声的熵增量由[精度凸性](../isolation/volume.md#单位体积的信息)及终端导数给 (4)。对递增正交坐标取极限，有限表中给余量的预测先由整表上盖，熵按有限坐标取上确界，得到 (4) 及同样的熵差等式。各熵有限见[任意板 (1)](sheet.md#结论)。

以下先取 $L$ 为二幂。选 $a\le1/2$、$B=a^{-3}$ 为二幂，$L\ge B$。令 $Q$ 投到边长 $a$ 的格胞常数。由[整表位移 (2)](sheet.md#结论)，
$$
              E\|(1-Q)m\|_2^2\le C\lambda v a^{3/2-q}.
$$
在每胞内用该胞平均，误差由 $|z|\le\sqrt3 a$ 的位移平方积分再除以胞体积即可。把第一坐标轴按长度 $B$ 切开。在每条横向固定的格列中，各长 $B$ 的段只取其标准格胞向量的连续 $K$ 阶差的张成，$K=8$，两色分别取。投影到所有这些方向记为 $P$。每段至多丢失 $K$ 个维度，故
$$
                   \operatorname{rank}(Q-P)\le C v/(B a^2)=C va .
$$
由[低秩投影 (3)](sheet.md#结论)和 (4)，当 $a$ 充分小时，
$$
           \mathcal E\le\mathcal E_P+
                C v\lambda^2\big(a^{3/2-q}+a^{(q-1)/2}\big).         \tag{5}
$$

## 截裁和有限差

对一段格列取所述子空间的任意正交单位基。每个基向量都是 $K$ 阶差的系数绝对值和至多 $C(B/a)^{K+1}$ 的线性组合。事实上在长 $B/a$ 的表上逐次作前缀和可逆转每个差，给每个系数付至多 $B/a$ 的因子；存在表示保证右端没有剩余。用基向量测磁信号，记全表为 $X$，维数 $n\le C v a^{-3}$。

标准胞向量的磁读数为
$$
              a^{3/2-\Delta}\frac1a\int_0^a X_t\,dt ,
$$
$X_t$ 是在胞内该法向高度的一侧面窗，取平行正方形的均值乘 $a^\Delta$。有 $E e^{c X_t^2}\le C$，由面二点及 Wick。取光滑奇函数 $\rho_T$，在 $[-T,T]$ 等于恒等函数，外侧截到模至多 $2T$，前两阶导数一致有界，$T=a^{-1}$。把每枚 $X_t$ 换成 $\rho_T(X_t)$，再取同样的格列投影和基，得到 $\widetilde X$。由正交收缩，
$$
    E(\|X\|^2+\|\widetilde X\|^2)\le C v a^{-3},\qquad
          E\|X-\widetilde X\|^2\le C v a^{-3} e^{-c T^2}.
$$
$\widetilde X$ 是[有界消矩表](polymer.md#表和结论)，每个基向量的中心可取所在段的中心，全部几何、重数、窗权和截裁费用都只有 $a^{-1}$ 的固定幂。故其相对同协方差高斯的熵至多 $C v a^{-C_1}\lambda^{2+c_1}$，$c_1>0$ 固定。

核对截裁前后的熵差。令 $X_s=(1-s)X+s\widetilde X$，对应报告相对纯噪声的熵为 $D_s$。在有限表上作高斯卷积的微分，
$$
               D_s'=\lambda E\big\langle M_s X_s,\,
                                 M_s(\widetilde X-X)\big\rangle ,
$$
$M_s$ 为该实际报告的后验。确实报告密度的导数是信号速度乘密度的负散度，实际对纯噪声的对数梯度是 $\sqrt\lambda M_s X_s$。可先截到有限振幅再撤去，各信号在固定表上有次高斯尾，对数密度由 Jensen 及高斯卷积的上界在二次增长以内。对同协方差高斯的熵也有同一界，取与 $(X,\widetilde X)$ 同协方差的联合高斯并作相同插值。因而两份熵的变化合计至多 $C\lambda v a^{-3} e^{-c' T^2}$。由 (5)，
$$
       \mathcal E\le C v\left[
          \lambda^2(a^{3/2-q}+a^{(q-1)/2})
                +a^{-C_1}\lambda^{2+c_1}
                +\lambda a^{-3}e^{-c' a^{-2}}\right].
$$
选 $a$ 为与 $\lambda^\eta$ 可比的二幂，$\eta$ 固定充分小，即得 (1) 首式。$\lambda$ 远离零时直接用 (4) 和[整板估计](sheet.md)。


## 短板及高斯主项

若 $L<B$，则 $\lambda^2 v\le C\lambda^{2-6\eta}$。对有限正交报告表以 $f,g$ 记实际律和同协方差高斯对纯噪声的密度。两者前三阶 Hermite 系数相同。在任一偶数阶 $2n$，两者该阶的纯噪声二阶范数平方均至多
$$
                   \frac{\lambda^{2n}}{(2n)!}
                  ((2n-1)!!)^2\,\|\mathcal C\|_{\rm HS}^{2n}
                              \le (C\lambda^2 v)^n .
$$
用 Wick 对每个分离点磁矩按配对上盖，单个配对的张量二阶范数至多 $\|\mathcal C\|_{\rm HS}^n$，投到有限坐标不增。这里 $\|\mathcal C\|_{\rm HS}^2\le C v$，近处按三维积分，远处按二维积分。级数在二阶收敛时由各有限表的特征函数识别密度，奇数阶均为零。按高斯超收缩，$\|f-g\|_{L^4(\gamma)}\le C\lambda^2 v$。对 $g^{-1}$ 的二阶范数按协方差特征值逐个积分，上界为 $\exp(C\lambda^2\|\mathcal C\|_{\rm HS}^2)$，因为每个特征值乘 $\lambda$ 很小，行列式对数的一次项相消。故
$$
                 D_{\rm KL}(f\gamma\Vert g\gamma)
                      \le \int(f-g)^2/g\,d\gamma
                      \le C\lambda^4 v^2 .
$$
穷尽坐标即得首式。一般 $L$ 嵌入下一个二幂，面积只改固定倍。任意线性收缩作为真实报告的私有加工，在高斯参考上作同一个加工，亦得首式。

设 $c_i$ 为 $\mathcal C$ 的特征值。高斯的纯噪声熵是
$$
        \tfrac12\sum_i (\lambda c_i-\log(1+\lambda c_i)).
$$
保留核中 $|x-y|\le R$ 的部分，其算子范数由行和至多为 $C R^{2-q}$，相应余项的 Hilbert–Schmidt 范数平方至多 $C v R^{2-2q}$，$R\ge1$。因而 $c_i>2C R^{2-q}$ 的特征值平方和至多 $C' v R^{2-2q}$，在对应特征向量上估计余项即可。较小特征值用二阶 Taylor，故主项外的总误差至多
$$
                  C v\lambda^2(R^{2-2q}+\lambda R^{2-q}).
$$
取 $R=\lambda^{-1/3}$。同一论证用于任一线性收缩后的协方差，只需同时压缩两部分。合并 (1) 首式与熵差等式得次式。

## 从熵到同一噪声

由 (1) 次式在 $\lambda$ 两侧取相对宽度 $\lambda^{\epsilon/2}$ 的两条弦，按纯噪声熵的精度凸性及有限表导数公式，
$$
          E\|m\|_2^2=\lambda\|\mathcal C\|_{\rm HS}^2
                                    +O(v\lambda^{1+\epsilon/2}).    \tag{6}
$$
可先对有限投影取弦上界和下界，再穷尽所有坐标。相应有限投影的预测是整表预测先取条件平均再作有限秩投影，按 (1) 所用的平方可积性收敛。精度有正下界时直接用[整板上界](sheet.md)。

记 $\mathcal M=E[m\otimes m]$，则 $0\le\mathcal M\le\mathcal C$。用同一份白噪声和 $Y=\sqrt\lambda\,\Phi+W_0$，逐对确定方向有
$$
             E[m\otimes W_0]
                          =\sqrt\lambda(\mathcal C-\mathcal M).
$$
因此
$$
    E\|m-\sqrt\lambda\,\mathcal C W_0\|_2^2
       =E\|m\|_2^2-\lambda\|\mathcal C\|_{\rm HS}^2
                                 +2\lambda\operatorname{Tr}(\mathcal C\mathcal M).
$$
按上节特征值门槛，最后的迹至多
$C(R^{2-q} E\|m\|_2^2+v R^{2-2q})$。仍取 $R=\lambda^{-1/3}$，得某个 $c>0$ 使
$$
            E\|m-\sqrt\lambda\,\mathcal C W_0\|_2^2
                                    \le C v\lambda^{1+c} .          \tag{7}
$$
这一步保留了实际信号方向。直接将整张报告代入无穷板的裸核可能遇到远距发散。

## 去掉横向截断

固定 $\lambda$，先读无限板的全部报告，即 $b=1$。把 (7) 除以面积，按横向平移并用单位正方形参数 $u$ 表所测点的相对位置。各 $u$ 在开正方形内时，移至原点后的横截面为 $L([-u_1,1-u_1]\times[-u_2,1-u_2])$，随 $L$ 增大穷尽。条件预测由[逐点重构](../concentration/reconstruct.md)及鞅收敛，线性项由核平方可积收敛。Fatou 给
$$
    \int_0^1 E\left| M_1\Phi(0,t)-
            \sqrt\lambda \int_{S_\infty} G((0,t)-y)W_0(dy)\right|^2
                         dt\le C\lambda^{1+c} .
$$
这里 $M_1$ 的下标表示 $b=1$，精度仍为 $\lambda$。按[点态位移差 (7)](sheet.md#无限横向的点)，左侧被积向量除 $\sqrt\lambda$ 后在二阶空间有 $3/4-q/2$ 的一致模量。线性项甚至有 $3/2-q$ 的模量，由近球直接积分及远处的一阶核差得到。在每个 $t$ 旁边取长度 $\lambda^{c/2}$ 的单侧或双侧区间平均，即得 (2) 的 $b=1$ 版本，允许缩小正幂。

## 同一板内的任意振幅

在满表及独立白噪声 $W'$ 上取
$$
       Y_b=bY+\sqrt{1-b^2}\,W',
           \qquad W_b=bW_0+\sqrt{1-b^2}\,W' .
$$
于是 $M_b\Phi=E[M_1\Phi\mid Y_b]$，且
$$
                 E[W_0\mid Y_b]=b E[W_b\mid Y_b] .
$$
这是正交变换，未保留的白噪声独立于真实场及 $Y_b$。将满表的 (2) 投到 $Y_b$，只须把线性项中的 $E[W_b\mid Y_b]$ 换回 $W_b$。对 $|x-y|>R$ 直接用白噪声二阶范数，含外系数 $\sqrt\lambda$ 后的平方误差至多 $C\lambda R^{2-2q}$。在 $|x-y|\le R$ 用
$$
           E[W_b\mid Y_b]-W_b=\sqrt\lambda\, b(\Phi-M_b\Phi).
$$
按最小二乘及局部协方差的行和，含外系数后的平方误差至多 $C\lambda^2 R^{2-q}$，因为截断核的二阶范数一致有界。仍取上节的 $R$ 即得 (2)。最后以板厚 $d$ 为长度单位，原场乘 $d^\Delta$，报告的精度变成 $d^{3-q}$，恢复磁单位得到 (3)。
