# 两根强空轴的无体积二阶矩与空间尺度条件

研究推导，待复核。用[距离加权 (1)](interval.md)的真实活动路和记号，仍容许被动正场、易面差及任意有限偶周期。对固定 $0<\alpha\le1/2$，任意 $a\ge1$，
$$
 \boxed{\quad
      \mathbf E D^2
         \le C_\alpha S\theta^2
              \sum_x\left(\frac a{1+|x|}\right)^\alpha K_{0x}
                + C S\sum_{|x|>a/4} K_{0x}
                + C \sum_{|x|>a/4} |x|^3 K_{0x}.
       \quad}                                                       \tag{1}
$$
当 $a$ 已覆盖整个周期时可去掉两尾和。这也给出对每一 $\epsilon>0$ 的无条件版本
$$
                   \mathbf E D^2\le C_\epsilon S^{2+\epsilon}\theta^2 .
                                                                    \tag{2}
$$
不需要第三根等强空轴，也没有整盒体积。与希望的 $S^2\theta^2$ 还差任意小幂。包络 $\theta=\Theta(u)$ 的邻域指数可对全部 $\epsilon$ 统一选，因为[三次标记](triplet.md)的最大局部输运次数与 $\alpha$ 无关。

## 三条指定路径的远距离尾部

对 $x,z$ 为两枚有序标记、$u,v$ 为原端点，切开后指定 $ux,xz,zv$ 三条连接，设其质量为 $T_{xz;uv}$，每条按一根实际空轴计。把 $u,v$ 都取负，$x$ 两枚取正，$z$ 一正一负。这个实际荷矩至少含所要的连接。抽普通腿后，允许的配法或是 $zz,xu,xv$ 或是三组互连。反过来让 $x$ 为一正一负也可以。因此
$$
  T_{xz;uv}
     \le C K_{xz}(K_{xu} K_{zv}+K_{xv} K_{zu})
                        +C\min(K_{xu}K_{xv},K_{zu}K_{zv}).
$$
在[步列标记](interval.md#步列上的标记)产生的有限次度数因子下，同一上界成立。确实分别放宽到对应的整份荷矩后用该处的度数估计，再对两种放宽取小。对 $u,v$ 求和，末项不超过
$$
 C \left(\sum_u\sqrt{K_{xu}K_{zu}}\right)^2
       \le C S\sum_{|v|>|x-z|/3}K_{0v}.
$$
第二步分 $u$ 离哪一端超过两端间距的三分之一，再用 Cauchy。对 $|x-z|>a$ 的标记求和、除去 $V S$，第二项交换次序后，每个 $v$ 至多付 $C|v|^3$ 个相对位移。这给 (1) 的两项尾和。较近的标记直接按[距离加权 (1)](interval.md)支付。注意两枚不同访问标记的对数为 $D(D+1)/2$，已含一步项。

## 取消空间尾部的代价

在 (1) 取 $a=C_0 S\log(2+S)$，由[普通核尾界 (6)](interval.md#求和)令两项尾和有界。由[周期红外平方和](shell.md#从壳和到平方) $\sum_x K_{0x}^2\lesssim\sqrt S+S^2/V$，
$$
                \sum_x \frac{K_{0x}}{(1+|x|)^\alpha}
                 \lesssim S^{1-\alpha/2}+ S L^{-\alpha}.
$$
在 $\min(\sqrt S,L)$ 内用 Cauchy，外侧直接用总和。若 $L<a$，改用 $a=L$ 并去掉两尾和。故在全部情形下
$$
   \mathbf E D^2
       \lesssim_\alpha S^2\theta^2
                           (1+\sqrt S\log(2+S))^\alpha .
$$
取 $\alpha$ 足够小便是 (2)。

## 不损失包络的充分条件

对于任意一列真实图，若有 $a$ 使
$$
 \begin{aligned}
       \sum_x\left(\frac a{1+|x|}\right)^\alpha K_{0x}
           &\lesssim S,\\
       \sum_{|x|>a/4} (S+|x|^3)K_{0x}
           &\lesssim S^2\theta^2 ,
 \end{aligned}
$$
则 $\mathbf E D^2\lesssim S^2\theta^2$。第一项允许绝大部分核质量比 $\sqrt S$ 更分散，只要求向小尺度的质量有一个负次矩。第二项在整个周期已被覆盖时不要求。若这些条件成立且均值另有 $\mathbf E D\gtrsim S\theta$，便排除[窄相界检验 (3)](width.md#若相界比平均步数倒数还窄)中的长尾。没有在任意相界序列上证明以上条件。
